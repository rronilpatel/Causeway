"""
Default master checklist templates with enhanced, professional BA descriptions.
"""

DEFAULT_CHECKLIST_TEMPLATES = [
    # 🎯 Business Objectives & Context
    {
        "category": "🎯 Business Objectives & Context",
        "title": "Primary Goal of the Project",
        "description": "Identify and document the core operational objective, strategic intent, and primary capability driving this business request.",
        "sort_order": 1,
        "is_indented": False,
    },
    {
        "category": "🎯 Business Objectives & Context",
        "title": "Business Problem & Operational Bottlenecks",
        "description": "Specify the exact pain points, workflow delays, manual workarounds, or legacy limitations that necessitate this solution.",
        "sort_order": 2,
        "is_indented": False,
    },
    {
        "category": "🎯 Business Objectives & Context",
        "title": "Current Implementation Status & Baseline Context",
        "description": "Capture the current project phase, existing charter artifacts, and current architectural baseline before new changes.",
        "sort_order": 3,
        "is_indented": False,
    },
    {
        "category": "🎯 Business Objectives & Context",
        "title": "Target Key Performance Indicators (KPIs)",
        "description": "Define quantifiable metrics (e.g. 40% cycle time reduction, zero manual data reentry, <200ms processing) for ROI evaluation.",
        "sort_order": 4,
        "is_indented": False,
    },

    # 👥 Stakeholders & End Users
    {
        "category": "👥 Stakeholders & End Users",
        "title": "Primary Stakeholders & Sponsor Approval",
        "description": "Confirm executive sponsors, business product owners, lead BAs, and technical leads responsible for sign-off.",
        "sort_order": 5,
        "is_indented": False,
    },
    {
        "category": "👥 Stakeholders & End Users",
        "title": "User Personas & Operational Access Frequency",
        "description": "Document target user personas, concurrency expectations, access patterns, and peak operational schedules.",
        "sort_order": 6,
        "is_indented": False,
    },

    # 🔄 Current State vs Future State
    {
        "category": "🔄 Current State vs Future State",
        "title": "As-Is Process Mapping & Manual Touches",
        "description": "Detail current step-by-step workflow handoffs, email/spreadsheet touchpoints, and systemic friction areas.",
        "sort_order": 7,
        "is_indented": False,
    },
    {
        "category": "🔄 Current State vs Future State",
        "title": "To-Be Target Workflow & Automation Scope",
        "description": "Define expected automated intake, event-driven routing, rule execution, and system-of-record updates.",
        "sort_order": 8,
        "is_indented": False,
    },
    {
        "category": "🔄 Current State vs Future State",
        "title": "Scope Boundaries & Out-of-Scope Items",
        "description": "Establish explicit inclusions and exclusions to prevent scope creep during sprint execution.",
        "sort_order": 9,
        "is_indented": False,
    },
    {
        "category": "🔄 Current State vs Future State",
        "title": "Legacy System Cutoff & Decommissioning Plan",
        "description": "Formulate sunset timeline, data extraction strategy, and fallback procedures for legacy tools.",
        "sort_order": 10,
        "is_indented": True,
    },

    # ⚙️ Functional Requirements
    {
        "category": "⚙️ Functional Requirements",
        "title": "Core Functional Capabilities & User Interactions",
        "description": "Enumerate critical user-facing features, input forms, state transitions, and interactive controls required.",
        "sort_order": 11,
        "is_indented": False,
    },
    {
        "category": "⚙️ Functional Requirements",
        "title": "Business Rules & Conditional Logic Specifications",
        "description": "Document validation rules, threshold checks, decision tables, and automated exception routing logic.",
        "sort_order": 12,
        "is_indented": False,
    },
    {
        "category": "⚙️ Functional Requirements",
        "title": "Data Validation & Error Recovery Procedures",
        "description": "Specify client and server validation requirements, error notifications, and user remediation prompts.",
        "sort_order": 13,
        "is_indented": False,
    },

    # 🔌 Data & Integration Architecture
    {
        "category": "🔌 Data & Integration Architecture",
        "title": "Data Sources & System of Record Catalog",
        "description": "Catalog upstream data providers, downstream consumers, and primary persistence stores.",
        "sort_order": 14,
        "is_indented": False,
    },
    {
        "category": "🔌 Data & Integration Architecture",
        "title": "API Contracts, Schema Mapping & Protocols",
        "description": "Define REST/GraphQL endpoint contracts, request/response payload schemas, and authentication methods.",
        "sort_order": 15,
        "is_indented": False,
    },
    {
        "category": "🔌 Data & Integration Architecture",
        "title": "Data Quality, Hygiene & Deduplication Rules",
        "description": "Establish data cleansing rules, mandatory field constraints, and automated duplicate resolution.",
        "sort_order": 16,
        "is_indented": False,
    },
    {
        "category": "🔌 Data & Integration Architecture",
        "title": "Update Frequencies & Data Retention Policy",
        "description": "Specify batch vs real-time sync schedules, snapshot cadences, and regulatory retention windows.",
        "sort_order": 17,
        "is_indented": False,
    },

    # 🛡️ Security, Access Control & Non-Functional
    {
        "category": "🛡️ Security, Access Control & Non-Functional",
        "title": "Role-Based Access Control (RBAC) Matrix",
        "description": "Specify granular user roles, administrative privileges, and multi-tenant data boundaries.",
        "sort_order": 18,
        "is_indented": False,
    },
    {
        "category": "🛡️ Security, Access Control & Non-Functional",
        "title": "Data Security & Compliance Specifications",
        "description": "Mandate encryption standards (TLS 1.3 in transit, AES-256 at rest), key management, and regulatory compliance.",
        "sort_order": 19,
        "is_indented": False,
    },
    {
        "category": "🛡️ Security, Access Control & Non-Functional",
        "title": "System Availability & Performance SLAs",
        "description": "Set targeted uptime SLAs (e.g. 99.9%), API response limits (<200ms p95), and high-concurrency performance expectations.",
        "sort_order": 20,
        "is_indented": False,
    },

    # 📊 Reporting & Analytics
    {
        "category": "📊 Reporting & Analytics",
        "title": "Operational Dashboards & Executive Reports",
        "description": "Identify required real-time management views, historical reporting metrics, and CSV/PDF export formats.",
        "sort_order": 21,
        "is_indented": False,
    },
    {
        "category": "📊 Reporting & Analytics",
        "title": "Report Refresh Cadence & Distribution Roles",
        "description": "Define scheduled report generation cycles and recipient access permissions.",
        "sort_order": 22,
        "is_indented": False,
    },

    # ⚠️ Constraints, Risks & Dependencies
    {
        "category": "⚠️ Constraints, Risks & Dependencies",
        "title": "Timeline & Hard Milestone Deadlines",
        "description": "Document compliance deadlines, budget allocation boundaries, and target release windows.",
        "sort_order": 23,
        "is_indented": False,
    },
    {
        "category": "⚠️ Constraints, Risks & Dependencies",
        "title": "Technical Limitations & Legacy Constraints",
        "description": "Identify architectural constraints, browser/device compatibility requirements, and third-party API limits.",
        "sort_order": 24,
        "is_indented": False,
    },
    {
        "category": "⚠️ Constraints, Risks & Dependencies",
        "title": "Cross-Team Dependencies & Inter-System Contracts",
        "description": "Map dependencies on external infrastructure, platform teams, or third-party service providers.",
        "sort_order": 25,
        "is_indented": False,
    },

    # 🧪 Testing, Quality & Acceptance Criteria
    {
        "category": "🧪 Testing, Quality & Acceptance Criteria",
        "title": "Definition of Done (DoD) & Success Criteria",
        "description": "Establish testable success criteria for feature sign-off and production readiness.",
        "sort_order": 26,
        "is_indented": False,
    },
    {
        "category": "🧪 Testing, Quality & Acceptance Criteria",
        "title": "Gherkin Acceptance Criteria Scenarios",
        "description": "Formulate Given/When/Then test scenarios for developer implementation and QA validation.",
        "sort_order": 27,
        "is_indented": False,
    },
    {
        "category": "🧪 Testing, Quality & Acceptance Criteria",
        "title": "Edge Case & Disaster Recovery Validation",
        "description": "Define behavior under network failures, system timeouts, invalid payloads, and unexpected load spikes.",
        "sort_order": 28,
        "is_indented": True,
    },

    # 🚀 Implementation, Support & Release
    {
        "category": "🚀 Implementation, Support & Release",
        "title": "Target Release Schedule & Phased Rollout Plan",
        "description": "Specify canary/phased rollout strategies, user onboarding steps, and feature flag management.",
        "sort_order": 29,
        "is_indented": False,
    },
    {
        "category": "🚀 Implementation, Support & Release",
        "title": "Post-Implementation Support & Operational Hand-Off",
        "description": "Define Level 1-3 support escalation channels, monitoring alerts, and operational runbooks.",
        "sort_order": 30,
        "is_indented": False,
    },
]
