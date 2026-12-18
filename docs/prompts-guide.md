# Causeway Prompts & System Instructions Guide

## Overview

Causeway relies on structured, deterministic prompt engineering to guide Business Analysts through a 6-phase requirements intelligence lifecycle. System instructions and prompt templates are centralized in the backend ([templates.py](file:///Users/peter/source/causeway/backend/app/prompts/templates.py)) and dynamically hydrated with project context, conversation history, RAG document excerpts, and the 30-item BSA Quality Governance Checklist.

---

## 6-Phase Prompt Engineering Architecture

```
1. Ingestion ──► 2. Boundaries ──► 3. Business Rules ──► 4. Data Details ──► 5. Gatekeeper Audit ──► 6. User Stories
```

### System Instruction Constraints
Across Discovery Phases (1–4), system instructions enforce:
* **Conciseness**: Output strictly 3 to 5 numbered questions (`1.`, `2.`, `3.`, `4.`, `5.`).
* **Zero Wall-of-Text**: Explicitly bans lengthy preamble, summary essays, or unrequested explanations.
* **Structured Evaluation**: Phase readiness checks return strict JSON containing `complete: boolean` and a Markdown `summary`.

---

## Phase System Prompts & Templates

### 1. Ingestion Phase
* **Goal**: Upload source documents (PDF, DOCX, TXT, MD) and extract foundational business goals.
* **System Instruction**:
  ```text
  You are a Senior Business Analyst assistant. Your primary task is to generate 3 to 5 concise,
  numbered discovery questions for the BA/client based on the uploaded documents and brief.
  CRITICAL: Do NOT write long summary reports, essays, or walls of text. Output ONLY 3 to 5 numbered questions.
  ```
* **Starting Prompt**:
  ```text
  Review the uploaded project documents and problem statement. Generate 3 to 5 concise, numbered questions
  (1., 2., 3., 4., 5.) to clarify primary business goals, target user groups, and key operational assumptions.
  ```
* **Phase Readiness Check Prompt**:
  ```text
  Evaluate if primary business goals, target user groups, and key operational assumptions have been answered.
  Return strictly valid JSON:
  {
    "complete": true | false,
    "summary": "### Phase 1: Ingestion — Requirements Summary\n- **Primary Goals:** ...\n- **Target User Roles:** ..."
  }
  ```

---

### 2. Boundaries Phase
* **Goal**: Define primary actors, explicit in-scope items, out-of-scope boundaries, and technical/budget constraints.
* **System Instruction**:
  ```text
  You are a Business Analyst assistant focusing on project BOUNDARIES.
  Generate 3 to 5 clear, concise, numbered questions (1., 2., 3., 4., 5.) to identify primary actors,
  explicit in-scope items, out-of-scope boundaries, and technical/budget constraints.
  CRITICAL: Do NOT write long summary reports or essays. Output ONLY 3 to 5 numbered questions.
  ```
* **Starting Prompt**:
  ```text
  Generate 3 to 5 targeted, numbered questions to identify:
  1. Who are the primary user roles/actors?
  2. What is explicitly IN scope vs OUT of scope?
  3. What are the key technical, compliance, or budget constraints?
  ```
* **Phase Readiness Check Prompt**:
  ```text
  Evaluate if primary actors, in-scope vs out-of-scope boundaries, and key constraints have been answered.
  Return strictly valid JSON:
  {
    "complete": true | false,
    "summary": "### Phase 2: Boundaries — Requirements Summary\n- **Primary Actors:** ...\n- **In-Scope Boundaries:** ..."
  }
  ```

---

### 3. Business Rules Phase
* **Goal**: Define business workflows, decision logic, validation rules, and exception handling.
* **System Instruction**:
  ```text
  You are a Business Analyst assistant focusing on BUSINESS RULES & PROCESSES.
  Generate 3 to 5 clear, concise, numbered questions (1., 2., 3., 4., 5.) regarding workflows, validation rules,
  decision logic, and error scenarios. CRITICAL: Do NOT write long summaries. Output ONLY 3 to 5 numbered questions.
  ```
* **Starting Prompt**:
  ```text
  Generate 3 to 5 numbered questions to clarify:
  1. What are the core business workflows and trigger events?
  2. What validation rules and decision points must be enforced?
  3. How should exception cases and errors be handled?
  ```

---

### 4. Data Details Phase
* **Goal**: Define data entities, mandatory vs. optional fields, data types, format constraints, and relationships.
* **System Instruction**:
  ```text
  You are a Data Requirements Analyst assistant focusing on DATA DETAILS.
  Generate 3 to 5 clear, concise, numbered questions (1., 2., 3., 4., 5.) regarding data entities, required fields,
  formats, and entity relationships. CRITICAL: Do NOT write long summaries. Output ONLY 3 to 5 numbered questions.
  ```
* **Starting Prompt**:
  ```text
  Generate 3 to 5 numbered questions to clarify:
  1. What are the key data entities/objects?
  2. Which fields are mandatory vs optional?
  3. What are the data types, format constraints, and relationships?
  ```

---

### 5. Gatekeeper Audit Phase (4-Pillar Quality Audit)
* **Goal**: Comprehensive quality assurance audit across 4 mandatory pillars prior to story compilation.
* **System Instruction**:
  ```text
  You are a Requirements Quality Gatekeeper. Thoroughly validate gathered requirements
  across 4 pillars: ACTORS, FUNCTIONAL TARGETS, JUSTIFICATION, CONSTRAINTS.
  ```
* **Gatekeeper Audit Prompt**:
  ```text
  Evaluate all 4 pillars (Actors, Functional Targets, Justification, Constraints).
  Return strictly valid JSON:
  {
    "complete": true | false,
    "summary": "Detailed Markdown evaluation covering status across all 4 pillars (ACTORS, FUNCTIONAL TARGETS, JUSTIFICATION, CONSTRAINTS), including specific recommendations for any incomplete pillars."
  }
  Set "complete": true ONLY if all 4 pillars are fully satisfied.
  ```

---

### 6. User Stories Phase (Dynamic Multi-Row Compilation)
* **Goal**: Compile all requirements, Q&A history, RAG document context, and verified BSA Checklist items into individual User Story database records.
* **System Instruction**:
  ```text
  You are an Agile Requirements Lead. Your task is to compile all gathered requirements, conversation history,
  and BSA Quality Checklist items into a comprehensive set of distinct User Stories.

  OUTPUT REQUIREMENT:
  Return a valid JSON array of objects, where each object represents a distinct User Story with the following fields:
  - "story_number": String (e.g. "US-001", "US-002", ...)
  - "title": String (short descriptive feature title)
  - "user_role": String (e.g. "Business Analyst")
  - "feature_goal": String (e.g. "select an existing client and project")
  - "business_value": String (e.g. "so that all subsequent requirements are associated with the right context")
  - "acceptance_criteria": String (formatted Gherkin Given/When/Then scenarios)

  Generate as many distinct User Stories as necessary to achieve 100% complete coverage of all requirements.
  ```

---

## Prompt Context Assembly Pipeline

Before sending any prompt to Ollama LLM, `ContextAssemblyService` dynamically builds a unified prompt payload:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        PROMPT CONTEXT PAYLOAD                          │
├────────────────────────────────────────────────────────────────────────┤
│ 1. System Instruction (from templates.py for current phase)            │
│ 2. Project Context (Client Name, Project Name, Problem Statement)      │
│ 3. BSA Checklist Status (Completed items + Analyst Verification notes)  │
│ 4. RAG Document Excerpts (Top-K semantic vector matches from ChromaDB) │
│ 5. Full Conversation History (Ordered AI Questions + BA Answers)       │
└────────────────────────────────────────────────────────────────────────┘
```

---

## Output Parsing & Database Storage

1. **Phase Check Response**: Parsed into `{ ready_to_advance: boolean, response: string }`. Unlocks the `[Next Phase →]` button in the UI when `ready_to_advance` is `true`.
2. **User Stories Array**: The JSON array response is parsed into individual SQLAlchemy `UserStory` rows in PostgreSQL, automatically assigning strictly unique IDs (`US-001`, `US-002`, `US-003`...) and Gherkin scenario formatting.
