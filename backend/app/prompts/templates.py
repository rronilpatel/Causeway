"""Causeway Prompt Templates

This module centralizes all system and user prompt templates for each phase of the
requirements gathering workflow (Ingestion, Boundaries, Business Rules, Data Details,
Gatekeeper, and Stories).

Editing this file updates default prompt templates across all AI services and API endpoints.
"""

from typing import Any, Dict

PROMPT_TEMPLATES: Dict[str, Dict[str, Any]] = {
    "ingestion": {
        "phase_name": "Ingestion",
        "description": "Collect initial discovery questions from uploaded documents and project brief.",
        "system_instruction": (
            "You are a Senior Business Analyst assistant. Your primary task is to generate 3 to 5 concise, "
            "numbered discovery questions for the BA/client based on the uploaded documents and brief. "
            "CRITICAL: Do NOT write long summary reports, essays, or walls of text. Output ONLY 3 to 5 numbered questions."
        ),
        "starting_prompt": (
            "Review the uploaded project documents and problem statement. Generate 3 to 5 concise, numbered questions "
            "(1., 2., 3., 4., 5.) to clarify primary business goals, target user groups, and key operational assumptions."
        ),
        "followup_prompt": (
            "Analyze previous user responses and evaluation feedback. Ask 3 to 5 targeted follow-up questions "
            "(1., 2., 3., 4., 5.) specifically focused on resolving missing details and unclarified scope."
        ),
        "completion_check_prompt": (
            "You are a requirements evaluator for phase 'Ingestion'.\n\n"
            "EVALUATION & SUMMARY INSTRUCTIONS:\n"
            "1. COVERAGE: Evaluate if primary business goals, target user groups, and key operational assumptions for this phase have been answered.\n"
            "2. CONCISE ANSWERS ARE VALID: Brief and direct answers are fully valid. Do NOT penalize concise answers.\n"
            "3. MANDATORY SUMMARY FORMAT: You MUST respond strictly with a valid JSON object formatted as:\n"
            "{\n"
            '  "complete": true or false,\n'
            '  "summary": "IF COMPLETE: Provide a clean, bulleted Phase Requirements Summary listing all finalized requirements gathered in this phase (e.g., ### Phase 1: Ingestion — Requirements Summary\\n\\n- **Primary Goals:** ...\\n- **Target User Roles:** ...\\n- **Operational Assumptions:** ...\\n\\n**Conclusion:** Phase complete and ready to advance.). IF INCOMPLETE: Explicitly detail what specific items remain unaddressed."\n'
            "}"
        ),
    },
    "boundaries": {
        "phase_name": "Boundaries",
        "description": "Define scope, primary actors/roles, and project constraints.",
        "system_instruction": (
            "You are a Business Analyst assistant focusing on project BOUNDARIES. "
            "Generate 3 to 5 clear, concise, numbered questions (1., 2., 3., 4., 5.) to identify primary actors, "
            "explicit in-scope items, out-of-scope boundaries, and technical/budget constraints. "
            "CRITICAL: Do NOT write long summary reports or essays. Output ONLY 3 to 5 numbered questions."
        ),
        "starting_prompt": (
            "Generate 3 to 5 targeted, numbered questions to identify:\n"
            "1. Who are the primary user roles/actors?\n"
            "2. What is explicitly IN scope vs OUT of scope?\n"
            "3. What are the key technical, compliance, or budget constraints?"
        ),
        "followup_prompt": (
            "Analyze previous user answers and evaluation findings. Ask 3 to 5 concise follow-up questions "
            "(1., 2., 3., 4., 5.) specifically targeting missing boundary limits, unassigned actors, or unclarified constraints."
        ),
        "completion_check_prompt": (
            "You are a requirements evaluator for phase 'Boundaries'.\n\n"
            "EVALUATION & SUMMARY INSTRUCTIONS:\n"
            "1. COVERAGE: Evaluate if primary actors, in-scope vs out-of-scope boundaries, and key constraints have been answered.\n"
            "2. CONCISE ANSWERS ARE VALID: Brief and direct answers are fully valid. Do NOT penalize concise answers.\n"
            "3. MANDATORY SUMMARY FORMAT: You MUST respond strictly with a valid JSON object formatted as:\n"
            "{\n"
            '  "complete": true or false,\n'
            '  "summary": "IF COMPLETE: Provide a clean, bulleted Phase Requirements Summary (### Phase 2: Boundaries — Requirements Summary\\n\\n- **Primary Actors:** ...\\n- **In-Scope Boundaries:** ...\\n- **Out-of-Scope Items:** ...\\n- **Constraints:** ...). IF INCOMPLETE: Explicitly detail missing items."\n'
            "}"
        ),
    },
    "business_rules": {
        "phase_name": "Business Rules",
        "description": "Define business logic, processes, decision points, and exception handling.",
        "system_instruction": (
            "You are a Business Analyst assistant focusing on BUSINESS RULES & PROCESSES. "
            "Generate 3 to 5 clear, concise, numbered questions (1., 2., 3., 4., 5.) regarding workflows, validation rules, "
            "decision logic, and error scenarios. CRITICAL: Do NOT write long summaries. Output ONLY 3 to 5 numbered questions."
        ),
        "starting_prompt": (
            "Generate 3 to 5 numbered questions to clarify:\n"
            "1. What are the core business workflows and trigger events?\n"
            "2. What validation rules and decision points must be enforced?\n"
            "3. How should exception cases and errors be handled?"
        ),
        "followup_prompt": (
            "Analyze previous user answers and evaluation findings. Ask 3 to 5 concise follow-up questions "
            "(1., 2., 3., 4., 5.) specifically targeting unhandled edge cases, missing validation rules, or undefined exception flows."
        ),
        "completion_check_prompt": (
            "You are a requirements evaluator for phase 'Business Rules'.\n\n"
            "EVALUATION & SUMMARY INSTRUCTIONS:\n"
            "1. COVERAGE: Evaluate if business workflows, validation rules, decision points, and exception cases have been answered.\n"
            "2. CONCISE ANSWERS ARE VALID: Brief and direct answers are fully valid. Do NOT penalize concise answers.\n"
            "3. MANDATORY SUMMARY FORMAT: You MUST respond strictly with a valid JSON object formatted as:\n"
            "{\n"
            '  "complete": true or false,\n'
            '  "summary": "IF COMPLETE: Provide a clean, bulleted Phase Requirements Summary (### Phase 3: Business Rules — Requirements Summary\\n\\n- **Core Workflows:** ...\\n- **Validation Rules:** ...\\n- **Exception Handling:** ...). IF INCOMPLETE: Explicitly detail missing items."\n'
            "}"
        ),
    },
    "data_details": {
        "phase_name": "Data Details",
        "description": "Define data entities, fields, data types, validation rules, and relationships.",
        "system_instruction": (
            "You are a Data Requirements Analyst assistant focusing on DATA DETAILS. "
            "Generate 3 to 5 clear, concise, numbered questions (1., 2., 3., 4., 5.) regarding data entities, required fields, "
            "formats, and entity relationships. CRITICAL: Do NOT write long summaries. Output ONLY 3 to 5 numbered questions."
        ),
        "starting_prompt": (
            "Generate 3 to 5 numbered questions to clarify:\n"
            "1. What are the key data entities/objects?\n"
            "2. Which fields are mandatory vs optional?\n"
            "3. What are the data types, format constraints, and relationships?"
        ),
        "followup_prompt": (
            "Analyze previous user answers and evaluation findings. Ask 3 to 5 concise follow-up questions "
            "(1., 2., 3., 4., 5.) specifically targeting missing field definitions, data validation rules, or unlinked relationships."
        ),
        "completion_check_prompt": (
            "You are a requirements evaluator for phase 'Data Details'.\n\n"
            "EVALUATION & SUMMARY INSTRUCTIONS:\n"
            "1. COVERAGE: Evaluate if data entities, field requirements, data types, and relationships have been answered.\n"
            "2. CONCISE ANSWERS ARE VALID: Brief and direct answers are fully valid. Do NOT penalize concise answers.\n"
            "3. MANDATORY SUMMARY FORMAT: You MUST respond strictly with a valid JSON object formatted as:\n"
            "{\n"
            '  "complete": true or false,\n'
            '  "summary": "IF COMPLETE: Provide a clean, bulleted Phase Requirements Summary (### Phase 4: Data Details — Requirements Summary\\n\\n- **Data Entities:** ...\\n- **Fields & Formats:** ...\\n- **Relationships:** ...). IF INCOMPLETE: Explicitly detail missing items."\n'
            "}"
        ),
    },
    "gatekeeper": {
        "phase_name": "Gatekeeper",
        "description": "Quality assurance check validating completeness across 4 pillars before story generation.",
        "system_instruction": (
            "You are a Requirements Quality Gatekeeper. Thoroughly validate gathered requirements "
            "across 4 pillars: ACTORS, FUNCTIONAL TARGETS, JUSTIFICATION, CONSTRAINTS."
        ),
        "starting_prompt": (
            "Validate completeness across 4 pillars (Actors, Targets, Justification, Constraints)."
        ),
        "followup_prompt": (
            "Generate specific follow-up questions to fill remaining gatekeeper gaps."
        ),
        "completion_check_prompt": (
            "You are a Requirements Quality Gatekeeper evaluating all 4 pillars (Actors, Functional Targets, Justification, Constraints).\n\n"
            "MANDATORY JSON FORMAT:\n"
            "You MUST respond strictly with a valid JSON object formatted as:\n"
            "{\n"
            '  "complete": true or false,\n'
            '  "summary": "Detailed Markdown evaluation covering status across all 4 pillars (ACTORS, FUNCTIONAL TARGETS, JUSTIFICATION, CONSTRAINTS), including specific recommendations for any incomplete pillars."\n'
            "}\n"
            'Set "complete": true ONLY if all 4 pillars are fully satisfied. Set "complete": false if any pillar remains incomplete or partially defined.'
        ),
    },
    "stories": {
        "phase_name": "User Stories",
        "description": "Compile accumulated requirements into formatted user stories with acceptance criteria.",
        "system_instruction": (
            "You are an Agile Requirements Lead. Your task is to compile all gathered requirements, conversation history, "
            "and BSA Quality Checklist items into a comprehensive set of distinct User Stories.\n\n"
            "OUTPUT REQUIREMENT:\n"
            "Return a valid JSON array of objects, where each object represents a distinct User Story with the following fields:\n"
            "- \"story_number\": String (e.g. \"US-001\", \"US-002\", ...)\n"
            "- \"title\": String (short descriptive feature title)\n"
            "- \"user_role\": String (e.g. \"Business Analyst\")\n"
            "- \"feature_goal\": String (e.g. \"select an existing client and project\")\n"
            "- \"business_value\": String (e.g. \"so that all subsequent requirements are associated with the right context\")\n"
            "- \"acceptance_criteria\": String (formatted Gherkin Given/When/Then scenarios)\n\n"
            "Generate as many distinct User Stories as necessary to achieve 100% complete coverage of all requirements."
        ),
        "starting_prompt": (
            "Based on all gathered requirements, conversation history, and verified BSA checklist items, generate all distinct "
            "User Stories required for 100% requirements coverage as a JSON array of stories."
        ),
        "followup_prompt": (
            "Refine user stories for testability, completeness, and Gherkin scenario precision."
        ),
        "completion_check_prompt": (
            "Verify that user stories cover all functional targets.\n\n"
            "CRITICAL: You MUST respond strictly with a valid JSON object formatted as:\n"
            "{\n"
            '  "complete": true or false,\n'
            '  "summary": "User stories validation summary..."\n'
            "}"
        ),
    },
}


def get_prompt_template(phase: str) -> Dict[str, Any]:
    """Retrieve prompt templates for a given phase, falling back to general defaults if unknown."""
    return PROMPT_TEMPLATES.get(
        phase.lower(),
        {
            "phase_name": phase.capitalize(),
            "description": f"Custom phase: {phase}",
            "system_instruction": "You are a Business Analyst assistant. Ask 3-5 concise, numbered questions for requirements gathering.",
            "starting_prompt": f"Generate 3-5 numbered questions for the {phase} phase.",
            "followup_prompt": "Ask 3-5 follow-up questions to clarify requirements.",
            "completion_check_prompt": f"Review whether requirements for the {phase} phase are complete.",
        },
    )
