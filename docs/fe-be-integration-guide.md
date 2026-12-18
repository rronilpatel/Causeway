# Causeway Frontend & Backend Integration Guide

## Overview & Architecture

Causeway guides a Business Analyst (BA) through a structured, multi-phase requirements intelligence process. The system combines:

1. **FastAPI Backend**: Manages project state, conversation history, document RAG indexing, prompt assembly, and AI inference.
2. **Next.js Frontend**: Provides a phase-aware UI, chat interaction panel, document upload interface, phase completion indicators, and user story export tools.
3. **Project Context & Briefs**: Each project includes an optional `problem_statement` and `project_brief`. `ContextAssemblyService` automatically injects these into every AI prompt across all phases to ensure persistent context.
4. **Centralized Prompt Management**: Prompts are stored in the backend (`app/prompts/templates.py`) and accessible via `GET /api/prompts`. The frontend can query these default prompts or pass custom prompt overrides in API request payloads.
5. **Stateless AI Orchestration & Checklist-Aware Context Assembly**: Every AI request constructs a fresh system context combining project problem statement/brief, project phase rules, unverified governance checklist targets for the current phase, past Q&A conversation history from PostgreSQL, and relevant document vector chunks from ChromaDB. During Phase 6 (User Story Compilation), all 30 verified checklist items and custom BA notes are injected into the LLM prompt.

---

## Workflow State Machine

The workflow progresses linearly through 6 distinct phases:

```
INGESTION ──► BOUNDARIES ──► BUSINESS_RULES ──► DATA_DETAILS ──► GATEKEEPER ──► STORIES
```

### Phase Summary

| Phase | Goal | Primary API Calls | FE UI Component |
|---|---|---|---|
| **1. INGESTION** | Collect source material (briefs, specs, transcripts) | `GET /api/rag/documents/{id}`<br>`POST /api/rag/upload` | File Upload & Uploaded Document List |
| **2. BOUNDARIES** | Define scope, actors/roles, and constraints | `POST .../generate-questions`<br>`POST /api/projects/{id}/conversations/` | Interactive Q&A Chat Panel |
| **3. BUSINESS_RULES** | Define logic, workflows, decision points, and exceptions | `POST .../generate-questions`<br>`POST /api/projects/{id}/conversations/` | Interactive Q&A Chat Panel |
| **4. DATA_DETAILS** | Define entities, fields, data types, and validation rules | `POST .../generate-questions`<br>`POST /api/projects/{id}/conversations/` | Interactive Q&A Chat Panel |
| **5. GATEKEEPER** | Audit completeness across 4 pillars (Actors, Targets, Value, Constraints) | `POST .../gatekeeper` | Quality Audit Checklist & Gap Filler |
| **6. STORIES** | Generate user stories with Given/When/Then acceptance criteria | `POST .../stories` | Story Cards & Markdown Export |

### Dynamic Phase Metadata Endpoint (`GET /api/projects/phases`)

To avoid hardcoding phase keys, labels, or step numbers in the frontend, query the phases API:

```http
GET /api/projects/phases
Authorization: Basic <credentials>
```

**Response (`200 OK`)**:
```json
{
  "phases": [
    { "key": "ingestion", "label": "Ingestion", "step": 1, "description": "Document upload phase" },
    { "key": "boundaries", "label": "Boundaries", "step": 2, "description": "Scope, actors, and constraints" },
    { "key": "business_rules", "label": "Business Rules", "step": 3, "description": "Logic, workflows, decision points" },
    { "key": "data_details", "label": "Data Details", "step": 4, "description": "Entities, fields, validation" },
    { "key": "gatekeeper", "label": "Gatekeeper", "step": 5, "description": "4-pillar completeness audit" },
    { "key": "stories", "label": "User Stories", "step": 6, "description": "User story compilation" }
  ]
}
```

---

## Project Context & Problem Statement

When creating or updating a project, the frontend can pass a `problem_statement` and `project_brief`. While optional during creation, providing them supplies the AI with continuous background context across all workflow phases.

### Project Schema
```json
{
  "name": "Insurance Claims Portal",
  "title": "Customer Self-Service Claims Processing",
  "problem_statement": "Customers experience 14-day delays submitting accident claims via email, leading to high call volume and poor CSAT.",
  "project_brief": "Build a responsive web portal allowing policyholders to upload loss photos, file claims, and track settlement status in real time."
}
```

---

## Prompt Management & Overrides

### 1. View Registered Default Prompts
The frontend can query all default system instructions, starting prompts, follow-ups, and completion check prompts:

```http
GET /api/prompts/
Authorization: Basic <credentials>
```
**Response (`200 OK`)**:
```json
{
  "boundaries": {
    "phase_name": "Boundaries",
    "description": "Define scope, primary actors/roles, and project constraints.",
    "system_instruction": "You are a Business Analyst assistant focusing on project BOUNDARIES...",
    "starting_prompt": "Generate targeted questions to identify:\n1. Who are the primary users/actors...",
    "followup_prompt": "The previous answers mentioned roles or features...",
    "completion_check_prompt": "Review the conversation history for the BOUNDARIES phase..."
  },
  "business_rules": { ... },
  "data_details": { ... },
  "gatekeeper": { ... },
  "stories": { ... }
}
```

### 2. Overriding Prompts at Runtime
Every workflow endpoint (`/generate-questions`, `/phase-check`, `/gatekeeper`, `/stories`) accepts an optional JSON payload to override the prompt or system message on the fly:

```json
{
  "user_prompt": "Focus specifically on compliance constraints for HIPAA regulations.",
  "system_message_override": "You are a healthcare compliance analyst."
}
```

---

## Step-by-Step FE-BE Interaction Flow

### Step 1: Create Client & Project
```http
POST /api/clients/
Body: { "name": "Acme Corp", "output_style_template": "markdown" }

POST /api/clients/{client_id}/projects/
Body: {
  "name": "Claims Portal",
  "title": "Customer Claims Processing System",
  "problem_statement": "Manual paper claim processing takes 14+ days.",
  "project_brief": "Web portal for online claims filing with real-time status updates."
}
```

### Step 2: Phase 1 — Ingestion & RAG Document Management

#### 1. Check Previously Uploaded Documents
To avoid uploading the same file multiple times, call the document listing endpoint:
```http
GET /api/rag/documents/{project_id}
```
**Response (`200 OK`)**:
```json
{
  "project_id": "c1f7a228-56b1-4f10-90fb-293d6a1b24ef",
  "documents": [
    {
      "document_id": "c1f7a228-56b1-4f10-90fb-293d6a1b24ef-a1b2c3d4",
      "filename": "project_brief.pdf",
      "doc_type": "pdf",
      "total_chunks": 12
    }
  ]
}
```

#### 2. Upload New Source Document
Upload documents (PDF, DOCX, TXT, Markdown) into the ChromaDB vector database for RAG retrieval:
```http
POST /api/rag/upload?project_id={project_id}
Content-Type: multipart/form-data
File: brief.pdf
```

### Step 3: Advance Phase
When documents are uploaded, advance from `INGESTION` to `BOUNDARIES`:
```http
PUT /api/clients/{client_id}/projects/{project_id}/advance
```
**Response (`200 OK`)**:
```json
{
  "project_id": "...",
  "phase": "boundaries",
  "status": "active"
}
```

### Step 4: Questions & Answers (Chat Loop)
For phases `BOUNDARIES`, `BUSINESS_RULES`, and `DATA_DETAILS`:

1. **Request AI Questions**:
   ```http
   POST /api/clients/{client_id}/projects/{project_id}/generate-questions
   Body: {}  // Or optional prompt override
   ```
   **Response**:
   ```json
   {
     "response": "Who are the primary actors for the Claims Portal, and what access levels do they require?",
     "model": "gemma4:e2b",
     "ready_to_advance": false
   }
   ```
2. **Store AI Question in DB**:
   ```http
   POST /api/projects/{project_id}/conversations/
   Body: { "role": "ai", "content": "<AI Question>", "phase": "boundaries" }
   ```
3. **User Replies in Chat Panel**:
   ```http
   POST /api/projects/{project_id}/conversations/
   Body: { "role": "user", "content": "Primary actors are Policyholders, Adjusters, and Admins.", "phase": "boundaries" }
   ```

### Step 5: Phase Completion Check
Before advancing to the next phase, test if enough details have been gathered:
```http
POST /api/clients/{client_id}/projects/{project_id}/phase-check
```
**Response**:
```json
{
  "response": "{\"complete\": true, \"missing\": [], \"summary\": \"Actors and scope boundaries are fully defined.\"}",
  "model": "gemma4:e2b",
  "ready_to_advance": true
}
```
If `ready_to_advance` is `true`, the FE enables the **Next Phase** button.

### Step 6: Phase 5 — Gatekeeper Audit
When reaching `GATEKEEPER`, evaluate overall project completeness across all 4 pillars. The audit report and pass status are automatically persisted to PostgreSQL (`projects.gatekeeper_audit` and `projects.gatekeeper_passed`):
```http
POST /api/clients/{client_id}/projects/{project_id}/gatekeeper
```
To fetch a previously saved Gatekeeper Audit without re-running inference:
```http
GET /api/clients/{client_id}/projects/{project_id}/gatekeeper
```
**Response**:
```json
{
  "gatekeeper_audit": "### 🛡️ Gatekeeper Audit Evaluation Report\n...",
  "gatekeeper_passed": true,
  "generated": true
}
```
To clear or re-audit:
```http
DELETE /api/clients/{client_id}/projects/{project_id}/gatekeeper
```
**Response**:
```json
{
  "response": "### Gatekeeper Audit\n1. ACTORS: COMPLETE\n2. FUNCTIONAL TARGETS: COMPLETE\n3. JUSTIFICATION: COMPLETE\n4. CONSTRAINTS: COMPLETE",
  "model": "gemma4:e2b",
  "ready_to_advance": true
}
```

### Step 7: Phase 6 — Story Generation
Generate formatted user stories:
```http
POST /api/clients/{client_id}/projects/{project_id}/stories
```
**Response**:
```json
{
  "response": "### User Stories\n\n#### Story 1: Submit Claim\n**As a** Policyholder,\n**I want** to submit a new claim with supporting photos,\n**So that** I can request reimbursement.\n\n**Acceptance Criteria:**\n- **Given** an authenticated policyholder on the portal...\n- **When** they fill out claim details and upload photos...\n- **Then** a new claim record is created in Pending state.",
  "model": "gemma4:e2b"
}
```

---

## Complete API Reference Table

| Method | Endpoint Path | Description | Authentication |
|---|---|---|---|
| `GET` | `/api/prompts/` | List all phase prompt templates | Basic Auth |
| `GET` | `/api/prompts/{phase}` | Get prompt template for specific phase | Basic Auth |
| `POST` | `/api/clients/` | Create a new client | Basic Auth |
| `POST` | `/api/clients/{client_id}/projects/` | Create a new project with optional `problem_statement` & `project_brief` | Basic Auth |
| `GET` | `/api/clients/{client_id}/projects/{project_id}` | Get project metadata, phase, problem statement, & brief | Basic Auth |
| `PUT` | `/api/clients/{client_id}/projects/{project_id}` | Update project fields (title, status, phase, problem statement, brief) | Basic Auth |
| `PUT` | `/api/clients/{client_id}/projects/{project_id}/advance` | Advance project to next phase | Basic Auth |
| `GET` | `/api/projects/{project_id}/checklist/` | Get project's persistent 30 BSA quality checklist items | Basic Auth |
| `PATCH` | `/api/projects/{project_id}/checklist/{item_id}` | Update item completion status, notes, & verification doc | Basic Auth |
| `GET` | `/api/projects/{project_id}/checklist/summary` | Get completion percentage & 100% complete status boolean | Basic Auth |
| `GET` | `/api/rag/documents/{project_id}` | List all uploaded documents for a project (titles, types, chunk count) | Basic Auth |
| `POST` | `/api/rag/upload?project_id={id}` | Upload source document for RAG indexing | Basic Auth |
| `DELETE` | `/api/rag/documents/{project_id}` | Delete all uploaded RAG documents for a project | Basic Auth |
| `POST` | `/api/clients/{client_id}/projects/{project_id}/generate-questions` | Generate AI questions for current phase | Basic Auth |
| `POST` | `/api/clients/{client_id}/projects/{project_id}/phase-check` | Check if current phase criteria are complete | Basic Auth |
| `POST` | `/api/clients/{client_id}/projects/{project_id}/gatekeeper` | Run 4-pillar quality audit | Basic Auth |
| `POST` | `/api/clients/{client_id}/projects/{project_id}/stories` | Compile requirements into User Stories (Requires 100% Checklist + Gatekeeper Pass) | Basic Auth |
| `POST` | `/api/projects/{project_id}/conversations/` | Add a message (AI or User) to conversation log | Basic Auth |
| `GET` | `/api/projects/{project_id}/conversations/` | Get full Q&A conversation history | Basic Auth |

---

## Frontend Integration Code Example (TypeScript / Next.js)

```typescript
// lib/causewayApi.ts

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
const AUTH_HEADER = "Basic " + btoa("causeway:causeway_secret");

export enum ProjectPhase {
  INGESTION = "ingestion",
  BOUNDARIES = "boundaries",
  BUSINESS_RULES = "business_rules",
  DATA_DETAILS = "data_details",
  GATEKEEPER = "gatekeeper",
  STORIES = "stories",
}

export interface PhaseMetadata {
  key: ProjectPhase;
  label: string;
  step: number;
  description: string;
}

export interface ChecklistItem {
  id: string;
  category: string;
  title: string;
  description: string;
  completed: boolean;
  status: string;
  notes?: string;
  verified_by?: string;
  source_doc?: string;
}

export async function apiFetch<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers: {
      "Authorization": AUTH_HEADER,
      "Content-Type": "application/json",
      ...options.headers,
    },
  });

  if (!response.ok) {
    let errorDetail = `API Error ${response.status}: ${response.statusText}`;
    try {
      const data = await response.json();
      if (data?.detail) {
        errorDetail = typeof data.detail === 'string' ? data.detail : JSON.stringify(data.detail);
      }
    } catch {
      errorDetail = await response.text();
    }
    throw new Error(errorDetail);
  }

  return response.json();
}

// 1. Fetch valid workflow phases for FE step bar & navigation
export async function getWorkflowPhases() {
  return apiFetch<{ phases: PhaseMetadata[] }>("/api/projects/phases");
}

// 2. Fetch BSA Quality Checklist Items
export async function getProjectChecklist(projectId: string) {
  return apiFetch<ChecklistItem[]>(`/api/projects/${projectId}/checklist/`);
}

// 3. Update Checklist Item Status or Notes
export async function updateChecklistItem(
  projectId: string,
  itemId: string,
  payload: { completed?: boolean; status?: string; notes?: string }
) {
  return apiFetch<ChecklistItem>(`/api/projects/${projectId}/checklist/${itemId}`, {
    method: "PATCH",
    body: JSON.stringify(payload),
  });
}

// 4. Create Project with optional problem statement & brief
export async function createProject(
  clientId: string,
  data: {
    name: string;
    title?: string;
    problem_statement?: string;
    project_brief?: string;
  }
) {
  return apiFetch(`/api/clients/${clientId}/projects/`, {
    method: "POST",
    body: JSON.stringify(data),
  });
}

// 5. Generate Final User Stories (Enforces Dual Prerequisites)
export async function generateUserStories(clientId: string, projectId: string) {
  return apiFetch<{ response: string; model: string }>(
    `/api/clients/${clientId}/projects/${projectId}/stories`,
    { method: "POST" }
  );
}
```
