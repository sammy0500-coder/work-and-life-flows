"""Workflow template discovery and recommendations."""

from fastapi import APIRouter, Query
from typing import Optional

from services.template_discovery import (
    TemplateDiscoveryService,
    WorkflowDomain,
    PERSONAL_WORKFLOW_PATTERNS,
    WORK_WORKFLOW_PATTERNS
)

router = APIRouter()

# Initialize service (no O*NET credentials for now)
discovery = TemplateDiscoveryService()


@router.get("/domains")
async def list_domains():
    """List all workflow domains (personal and work)."""
    return await discovery.get_all_domains()


@router.get("/domains/{domain}")
async def get_domain_templates(domain: str):
    """Get templates for a specific domain."""
    try:
        domain_enum = WorkflowDomain(domain)
        templates = await discovery.get_templates_for_domain(domain_enum)
        return {
            "domain": domain,
            "templates": templates
        }
    except ValueError:
        return {"error": f"Unknown domain: {domain}"}


@router.get("/personal")
async def list_personal_templates():
    """Get all personal life workflow templates."""
    return PERSONAL_WORKFLOW_PATTERNS


@router.get("/work")
async def list_work_templates():
    """Get all work domain workflow templates."""
    return WORK_WORKFLOW_PATTERNS


@router.get("/search")
async def search_templates(
    q: str = Query(..., description="Search query"),
    source: Optional[str] = Query(None, description="Filter by source: n8n, builtin")
):
    """Search templates across all sources."""
    results = []

    # Search built-in patterns
    q_lower = q.lower()
    for domain, patterns in {**PERSONAL_WORKFLOW_PATTERNS, **WORK_WORKFLOW_PATTERNS}.items():
        for pattern in patterns:
            if q_lower in pattern["name"].lower() or q_lower in pattern["description"].lower():
                results.append({
                    **pattern,
                    "domain": domain.value,
                    "source": "builtin"
                })

    # Search n8n community templates
    if source != "builtin":
        try:
            n8n_results = await discovery.search_n8n_templates(q)
            for template in n8n_results[:20]:
                results.append({
                    "id": template.get("id"),
                    "name": template.get("name"),
                    "description": template.get("description", ""),
                    "source": "n8n",
                    "n8n_url": f"https://n8n.io/workflows/{template.get('id')}"
                })
        except Exception:
            pass  # Gracefully handle n8n API failures

    return {"query": q, "results": results}


@router.get("/occupation/{job_title}")
async def get_occupation_templates(job_title: str):
    """Get workflow suggestions based on job title/occupation."""
    # This would use O*NET API if configured
    suggestions = await discovery.get_occupation_workflows(job_title)

    if not suggestions:
        # Return relevant work domain templates as fallback
        job_lower = job_title.lower()
        relevant = []

        domain_keywords = {
            WorkflowDomain.SALES_CRM: ["sales", "account", "business development"],
            WorkflowDomain.MARKETING: ["marketing", "content", "social media", "seo"],
            WorkflowDomain.CUSTOMER_SUPPORT: ["support", "customer", "service"],
            WorkflowDomain.HR_RECRUITING: ["hr", "recruiter", "talent", "people"],
            WorkflowDomain.SOFTWARE_DEVELOPMENT: ["developer", "engineer", "programmer"],
            WorkflowDomain.DATA_ANALYTICS: ["analyst", "data", "analytics"],
            WorkflowDomain.PROJECT_MANAGEMENT: ["project manager", "pm", "scrum"],
        }

        for domain, keywords in domain_keywords.items():
            if any(kw in job_lower for kw in keywords):
                relevant.extend(WORK_WORKFLOW_PATTERNS.get(domain, []))

        return {
            "job_title": job_title,
            "templates": relevant[:10],
            "source": "keyword_match"
        }

    return {
        "job_title": job_title,
        "templates": suggestions,
        "source": "onet"
    }


@router.get("/recommend")
async def recommend_templates(
    goals: str = Query(..., description="Comma-separated goals (e.g., 'save time on email, track expenses')"),
    role: Optional[str] = Query(None, description="Job role for work-related recommendations")
):
    """Get AI-powered template recommendations based on goals."""
    goal_list = [g.strip().lower() for g in goals.split(",")]

    recommendations = []

    # Keyword matching for now (can be replaced with LLM-based matching)
    keyword_patterns = {
        "email": ["Ticket Triage", "Response Drafting", "Receipt Scanner"],
        "expenses": ["Receipt Scanner", "Monthly Budget Report"],
        "fitness": ["Daily Workout Logger", "Sleep Tracker Analysis"],
        "productivity": ["Morning Briefing", "Weekly Planning Session", "Standup Aggregator"],
        "social": ["Content Scheduler", "AI Content Generator", "Engagement Monitor"],
        "sales": ["Lead Qualification", "Meeting Prep Agent", "Follow-up Sequence"],
        "code": ["PR Review Assistant", "Bug Triage", "Release Notes Generator"],
        "reports": ["Report Generator", "Sprint Report", "Campaign Performance Report"],
        "home": ["Smart Home Morning Routine", "Away Mode Security"],
        "schedule": ["Interview Scheduling", "Deadline Reminder"],
    }

    all_patterns = {**PERSONAL_WORKFLOW_PATTERNS, **WORK_WORKFLOW_PATTERNS}

    for goal in goal_list:
        for keyword, template_names in keyword_patterns.items():
            if keyword in goal:
                for domain, patterns in all_patterns.items():
                    for pattern in patterns:
                        if pattern["name"] in template_names:
                            recommendations.append({
                                **pattern,
                                "domain": domain.value,
                                "matched_goal": goal
                            })

    # Deduplicate
    seen = set()
    unique_recommendations = []
    for rec in recommendations:
        if rec["name"] not in seen:
            seen.add(rec["name"])
            unique_recommendations.append(rec)

    return {
        "goals": goal_list,
        "recommendations": unique_recommendations[:10]
    }
