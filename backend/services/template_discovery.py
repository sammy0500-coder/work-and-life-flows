"""Template Discovery Service - Pull workflow patterns from external APIs."""

import httpx
from typing import Optional
from dataclasses import dataclass
from enum import Enum


class WorkflowDomain(str, Enum):
    # Personal Life
    HEALTH_FITNESS = "health_fitness"
    FINANCE_BUDGETING = "finance_budgeting"
    HOME_AUTOMATION = "home_automation"
    TRAVEL_PLANNING = "travel_planning"
    FAMILY_COORDINATION = "family_coordination"
    LEARNING_EDUCATION = "learning_education"
    SOCIAL_MEDIA = "social_media"
    DAILY_ROUTINES = "daily_routines"

    # Work Domains
    SALES_CRM = "sales_crm"
    MARKETING = "marketing"
    CUSTOMER_SUPPORT = "customer_support"
    HR_RECRUITING = "hr_recruiting"
    PROJECT_MANAGEMENT = "project_management"
    SOFTWARE_DEVELOPMENT = "software_development"
    DATA_ANALYTICS = "data_analytics"
    CONTENT_CREATION = "content_creation"
    LEGAL_COMPLIANCE = "legal_compliance"
    FINANCE_ACCOUNTING = "finance_accounting"
    OPERATIONS = "operations"
    RESEARCH = "research"


@dataclass
class WorkflowTemplate:
    id: str
    name: str
    description: str
    domain: WorkflowDomain
    triggers: list[str]
    actions: list[str]
    integrations: list[str]
    source: str  # "onet", "n8n", "ifttt", "custom"


class ONetService:
    """O*NET API - Occupational tasks and work activities."""

    BASE_URL = "https://services.onetcenter.org/ws"

    def __init__(self, username: str, password: str):
        self.auth = (username, password)

    async def get_occupations(self, keyword: str = None) -> list[dict]:
        """Search occupations by keyword."""
        async with httpx.AsyncClient() as client:
            params = {"keyword": keyword} if keyword else {}
            resp = await client.get(
                f"{self.BASE_URL}/online/search",
                params=params,
                auth=self.auth,
                headers={"Accept": "application/json"}
            )
            return resp.json().get("occupation", [])

    async def get_occupation_tasks(self, onet_code: str) -> list[dict]:
        """Get tasks for a specific occupation."""
        async with httpx.AsyncClient() as client:
            resp = await client.get(
                f"{self.BASE_URL}/online/occupations/{onet_code}/details/tasks",
                auth=self.auth,
                headers={"Accept": "application/json"}
            )
            return resp.json().get("task", [])

    async def get_work_activities(self, onet_code: str) -> list[dict]:
        """Get detailed work activities for an occupation."""
        async with httpx.AsyncClient() as client:
            resp = await client.get(
                f"{self.BASE_URL}/online/occupations/{onet_code}/details/detailed_work_activities",
                auth=self.auth,
                headers={"Accept": "application/json"}
            )
            return resp.json().get("activity", [])


class N8nTemplateService:
    """n8n Community Templates API."""

    BASE_URL = "https://api.n8n.io/api"

    async def get_categories(self) -> list[dict]:
        """Get all template categories."""
        async with httpx.AsyncClient() as client:
            resp = await client.get(f"{self.BASE_URL}/templates/categories")
            return resp.json().get("categories", [])

    async def get_collections(self) -> list[dict]:
        """Get curated template collections."""
        async with httpx.AsyncClient() as client:
            resp = await client.get(f"{self.BASE_URL}/templates/collections")
            return resp.json().get("collections", [])

    async def search_templates(
        self,
        query: str = None,
        category: str = None,
        limit: int = 50
    ) -> list[dict]:
        """Search templates."""
        async with httpx.AsyncClient() as client:
            params = {"rows": limit}
            if query:
                params["search"] = query
            if category:
                params["category"] = category

            resp = await client.get(
                f"{self.BASE_URL}/templates/search",
                params=params
            )
            return resp.json().get("workflows", [])

    async def get_template(self, template_id: int) -> dict:
        """Get a specific template by ID."""
        async with httpx.AsyncClient() as client:
            resp = await client.get(f"{self.BASE_URL}/templates/workflows/{template_id}")
            return resp.json()


# Pre-defined workflow patterns for common use cases
PERSONAL_WORKFLOW_PATTERNS = {
    WorkflowDomain.HEALTH_FITNESS: [
        {
            "name": "Daily Workout Logger",
            "description": "Track workouts and log to spreadsheet",
            "triggers": ["manual", "schedule"],
            "actions": ["form_input", "spreadsheet_append", "notification"],
            "integrations": ["google_sheets", "notion", "fitbit"]
        },
        {
            "name": "Hydration Reminder",
            "description": "Send reminders to drink water throughout the day",
            "triggers": ["schedule"],
            "actions": ["notification"],
            "integrations": ["slack", "sms", "email"]
        },
        {
            "name": "Sleep Tracker Analysis",
            "description": "Analyze sleep data and provide weekly insights",
            "triggers": ["schedule"],
            "actions": ["api_fetch", "llm_analyze", "email_report"],
            "integrations": ["oura", "whoop", "apple_health", "openai"]
        },
        {
            "name": "Meal Planning Assistant",
            "description": "Generate weekly meal plans based on preferences",
            "triggers": ["schedule", "manual"],
            "actions": ["llm_generate", "calendar_create", "shopping_list"],
            "integrations": ["openai", "google_calendar", "todoist"]
        }
    ],
    WorkflowDomain.FINANCE_BUDGETING: [
        {
            "name": "Receipt Scanner",
            "description": "Extract receipt data from emails and log expenses",
            "triggers": ["email_received"],
            "actions": ["llm_extract", "spreadsheet_append", "categorize"],
            "integrations": ["gmail", "openai", "google_sheets"]
        },
        {
            "name": "Bill Payment Reminder",
            "description": "Send reminders before bills are due",
            "triggers": ["schedule"],
            "actions": ["calendar_check", "notification"],
            "integrations": ["google_calendar", "sms", "slack"]
        },
        {
            "name": "Investment Portfolio Alert",
            "description": "Monitor portfolio and alert on significant changes",
            "triggers": ["schedule"],
            "actions": ["api_fetch", "condition_check", "notification"],
            "integrations": ["alpaca", "yahoo_finance", "telegram"]
        },
        {
            "name": "Monthly Budget Report",
            "description": "Generate monthly spending analysis with AI insights",
            "triggers": ["schedule"],
            "actions": ["data_aggregate", "llm_analyze", "email_report"],
            "integrations": ["plaid", "openai", "email"]
        }
    ],
    WorkflowDomain.HOME_AUTOMATION: [
        {
            "name": "Smart Home Morning Routine",
            "description": "Automate lights, thermostat, and coffee maker on wake",
            "triggers": ["schedule", "alarm"],
            "actions": ["device_control", "parallel_execute"],
            "integrations": ["hue", "nest", "wemo"]
        },
        {
            "name": "Away Mode Security",
            "description": "Activate security cameras and randomize lights when away",
            "triggers": ["location_leave"],
            "actions": ["device_control", "notification"],
            "integrations": ["ring", "hue", "ifttt"]
        },
        {
            "name": "Energy Usage Monitor",
            "description": "Track energy usage and alert on anomalies",
            "triggers": ["schedule"],
            "actions": ["api_fetch", "condition_check", "notification"],
            "integrations": ["sense", "email"]
        }
    ],
    WorkflowDomain.DAILY_ROUTINES: [
        {
            "name": "Morning Briefing",
            "description": "Daily summary of weather, calendar, and news",
            "triggers": ["schedule"],
            "actions": ["api_fetch", "llm_summarize", "notification"],
            "integrations": ["weather_api", "google_calendar", "news_api", "openai"]
        },
        {
            "name": "End of Day Review",
            "description": "Journal prompt and task review at end of day",
            "triggers": ["schedule"],
            "actions": ["tasks_fetch", "llm_generate", "form_display"],
            "integrations": ["todoist", "notion", "openai"]
        },
        {
            "name": "Weekly Planning Session",
            "description": "AI-assisted weekly goal setting and scheduling",
            "triggers": ["schedule"],
            "actions": ["tasks_fetch", "calendar_check", "llm_plan", "tasks_create"],
            "integrations": ["todoist", "google_calendar", "openai"]
        }
    ],
    WorkflowDomain.SOCIAL_MEDIA: [
        {
            "name": "Content Scheduler",
            "description": "Schedule and post content across platforms",
            "triggers": ["schedule", "manual"],
            "actions": ["content_fetch", "multi_post"],
            "integrations": ["buffer", "twitter", "linkedin", "instagram"]
        },
        {
            "name": "Engagement Monitor",
            "description": "Track mentions and engagement metrics",
            "triggers": ["schedule"],
            "actions": ["api_fetch", "aggregate", "notification"],
            "integrations": ["twitter", "instagram", "slack"]
        },
        {
            "name": "AI Content Generator",
            "description": "Generate social posts from blog content",
            "triggers": ["rss_new", "manual"],
            "actions": ["content_fetch", "llm_generate", "review_queue"],
            "integrations": ["rss", "openai", "notion"]
        }
    ]
}

WORK_WORKFLOW_PATTERNS = {
    WorkflowDomain.SALES_CRM: [
        {
            "name": "Lead Qualification",
            "description": "Score and route incoming leads with AI",
            "triggers": ["form_submit", "webhook"],
            "actions": ["llm_analyze", "crm_update", "slack_notify", "email_send"],
            "integrations": ["hubspot", "salesforce", "openai", "slack"]
        },
        {
            "name": "Follow-up Sequence",
            "description": "Automated follow-up emails based on engagement",
            "triggers": ["crm_event", "schedule"],
            "actions": ["condition_check", "email_send", "crm_update"],
            "integrations": ["salesforce", "outreach", "gmail"]
        },
        {
            "name": "Deal Alert",
            "description": "Notify team on deal stage changes",
            "triggers": ["crm_update"],
            "actions": ["condition_check", "slack_notify"],
            "integrations": ["salesforce", "hubspot", "slack"]
        },
        {
            "name": "Meeting Prep Agent",
            "description": "AI-generated briefing before sales calls",
            "triggers": ["calendar_event"],
            "actions": ["crm_fetch", "web_research", "llm_summarize", "email_send"],
            "integrations": ["google_calendar", "salesforce", "openai", "gmail"]
        }
    ],
    WorkflowDomain.MARKETING: [
        {
            "name": "Campaign Performance Report",
            "description": "Aggregate metrics and generate insights",
            "triggers": ["schedule"],
            "actions": ["api_fetch", "aggregate", "llm_analyze", "slack_post"],
            "integrations": ["google_analytics", "facebook_ads", "openai", "slack"]
        },
        {
            "name": "Content Repurposing",
            "description": "Transform long-form content into multiple formats",
            "triggers": ["manual", "content_publish"],
            "actions": ["content_fetch", "llm_transform", "multi_publish"],
            "integrations": ["wordpress", "openai", "linkedin", "twitter"]
        },
        {
            "name": "Competitor Monitor",
            "description": "Track competitor updates and pricing",
            "triggers": ["schedule"],
            "actions": ["web_scrape", "llm_analyze", "slack_alert"],
            "integrations": ["firecrawl", "openai", "slack"]
        }
    ],
    WorkflowDomain.CUSTOMER_SUPPORT: [
        {
            "name": "Ticket Triage",
            "description": "Categorize and prioritize support tickets",
            "triggers": ["ticket_created"],
            "actions": ["llm_classify", "ticket_update", "route"],
            "integrations": ["zendesk", "intercom", "openai"]
        },
        {
            "name": "Response Drafting",
            "description": "AI-draft responses for common issues",
            "triggers": ["ticket_created"],
            "actions": ["kb_search", "llm_generate", "draft_create"],
            "integrations": ["zendesk", "openai", "notion"]
        },
        {
            "name": "Escalation Alert",
            "description": "Alert managers on negative sentiment or VIP tickets",
            "triggers": ["ticket_updated"],
            "actions": ["llm_sentiment", "condition_check", "slack_notify"],
            "integrations": ["zendesk", "openai", "slack"]
        },
        {
            "name": "CSAT Follow-up",
            "description": "Send satisfaction survey after ticket resolution",
            "triggers": ["ticket_closed"],
            "actions": ["delay", "email_send", "response_log"],
            "integrations": ["zendesk", "typeform", "google_sheets"]
        }
    ],
    WorkflowDomain.HR_RECRUITING: [
        {
            "name": "Resume Screening",
            "description": "AI-powered initial resume review",
            "triggers": ["application_received"],
            "actions": ["document_parse", "llm_evaluate", "ats_update"],
            "integrations": ["greenhouse", "lever", "openai"]
        },
        {
            "name": "Interview Scheduling",
            "description": "Coordinate interview times across calendars",
            "triggers": ["ats_stage_change"],
            "actions": ["calendar_check", "email_send", "calendar_create"],
            "integrations": ["greenhouse", "google_calendar", "calendly"]
        },
        {
            "name": "Onboarding Checklist",
            "description": "Automate new hire setup tasks",
            "triggers": ["hire_confirmed"],
            "actions": ["tasks_create", "accounts_provision", "email_send"],
            "integrations": ["bamboohr", "okta", "slack", "gmail"]
        }
    ],
    WorkflowDomain.SOFTWARE_DEVELOPMENT: [
        {
            "name": "PR Review Assistant",
            "description": "AI code review and suggestions",
            "triggers": ["pr_opened"],
            "actions": ["code_fetch", "llm_review", "comment_post"],
            "integrations": ["github", "openai"]
        },
        {
            "name": "Bug Triage",
            "description": "Categorize and prioritize bug reports",
            "triggers": ["issue_created"],
            "actions": ["llm_classify", "issue_update", "slack_notify"],
            "integrations": ["github", "jira", "openai", "slack"]
        },
        {
            "name": "Release Notes Generator",
            "description": "Generate release notes from commits",
            "triggers": ["tag_created", "manual"],
            "actions": ["commits_fetch", "llm_summarize", "docs_update"],
            "integrations": ["github", "openai", "notion"]
        },
        {
            "name": "Incident Response",
            "description": "Coordinate incident response and post-mortem",
            "triggers": ["alert_triggered"],
            "actions": ["channel_create", "page_oncall", "runbook_fetch"],
            "integrations": ["pagerduty", "slack", "notion"]
        }
    ],
    WorkflowDomain.PROJECT_MANAGEMENT: [
        {
            "name": "Standup Aggregator",
            "description": "Collect and summarize daily standups",
            "triggers": ["schedule"],
            "actions": ["form_send", "responses_collect", "llm_summarize", "post"],
            "integrations": ["slack", "openai", "notion"]
        },
        {
            "name": "Deadline Reminder",
            "description": "Alert on approaching task deadlines",
            "triggers": ["schedule"],
            "actions": ["tasks_fetch", "condition_check", "slack_notify"],
            "integrations": ["asana", "jira", "slack"]
        },
        {
            "name": "Sprint Report",
            "description": "Generate weekly sprint progress report",
            "triggers": ["schedule"],
            "actions": ["tasks_fetch", "metrics_calculate", "llm_summarize", "email"],
            "integrations": ["jira", "openai", "gmail"]
        }
    ],
    WorkflowDomain.DATA_ANALYTICS: [
        {
            "name": "Report Generator",
            "description": "Automated data report with visualizations",
            "triggers": ["schedule", "manual"],
            "actions": ["query_run", "visualize", "pdf_generate", "email"],
            "integrations": ["bigquery", "metabase", "gmail"]
        },
        {
            "name": "Anomaly Alert",
            "description": "Detect and alert on metric anomalies",
            "triggers": ["schedule"],
            "actions": ["query_run", "anomaly_detect", "slack_alert"],
            "integrations": ["bigquery", "slack"]
        },
        {
            "name": "Data Quality Check",
            "description": "Validate data integrity and completeness",
            "triggers": ["schedule", "data_load"],
            "actions": ["query_run", "validate", "alert_on_fail"],
            "integrations": ["bigquery", "snowflake", "slack"]
        }
    ]
}


class TemplateDiscoveryService:
    """Main service for discovering and managing workflow templates."""

    def __init__(self, onet_credentials: tuple[str, str] = None):
        self.n8n = N8nTemplateService()
        self.onet = ONetService(*onet_credentials) if onet_credentials else None

    async def get_all_domains(self) -> list[dict]:
        """Get all workflow domains with descriptions."""
        return [
            {"id": d.value, "name": d.name.replace("_", " ").title(), "type": "personal" if d in [
                WorkflowDomain.HEALTH_FITNESS, WorkflowDomain.FINANCE_BUDGETING,
                WorkflowDomain.HOME_AUTOMATION, WorkflowDomain.TRAVEL_PLANNING,
                WorkflowDomain.FAMILY_COORDINATION, WorkflowDomain.LEARNING_EDUCATION,
                WorkflowDomain.SOCIAL_MEDIA, WorkflowDomain.DAILY_ROUTINES
            ] else "work"}
            for d in WorkflowDomain
        ]

    async def get_templates_for_domain(self, domain: WorkflowDomain) -> list[dict]:
        """Get workflow templates for a specific domain."""
        patterns = PERSONAL_WORKFLOW_PATTERNS.get(domain, [])
        patterns.extend(WORK_WORKFLOW_PATTERNS.get(domain, []))
        return patterns

    async def search_n8n_templates(self, query: str) -> list[dict]:
        """Search n8n community templates."""
        return await self.n8n.search_templates(query=query)

    async def get_occupation_workflows(self, job_title: str) -> list[dict]:
        """Get workflow suggestions based on occupation from O*NET."""
        if not self.onet:
            return []

        occupations = await self.onet.get_occupations(job_title)
        if not occupations:
            return []

        # Get tasks for top matching occupation
        onet_code = occupations[0].get("code")
        tasks = await self.onet.get_occupation_tasks(onet_code)
        activities = await self.onet.get_work_activities(onet_code)

        # Convert to workflow suggestions
        suggestions = []
        for task in tasks[:10]:
            suggestions.append({
                "name": f"Automate: {task.get('name', '')[:50]}",
                "description": task.get("name", ""),
                "source": "onet",
                "occupation": occupations[0].get("title"),
                "automatable": self._assess_automatability(task.get("name", ""))
            })

        return suggestions

    def _assess_automatability(self, task_description: str) -> str:
        """Simple heuristic to assess if a task is automatable."""
        automatable_keywords = [
            "schedule", "track", "monitor", "report", "send", "notify",
            "update", "log", "record", "generate", "compile", "aggregate",
            "alert", "remind", "sync", "backup", "export", "import"
        ]

        desc_lower = task_description.lower()
        matches = sum(1 for kw in automatable_keywords if kw in desc_lower)

        if matches >= 2:
            return "high"
        elif matches >= 1:
            return "medium"
        return "low"
