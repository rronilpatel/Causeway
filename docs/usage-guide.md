# Causeway Usage & Operating Guide

Causeway is an AI-driven requirements intelligence workspace that transforms project briefs, Teams transcripts, architecture specs, and analyst Q&A into developer-ready Agile user stories with Gherkin acceptance criteria.

---

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Prerequisites & Environment Setup](#prerequisites--environment-setup)
3. [Getting Started (Docker & Podman)](#getting-started-docker--podman)
4. [3-Panel User Interface Guide](#3-panel-user-interface-guide)
5. [6-Phase Workflow Lifecycle](#6-phase-workflow-lifecycle)
6. [BSA Quality Governance Checklist](#bsa-quality-governance-checklist)
7. [Gatekeeper Audit & Story Compilation Engine](#gatekeeper-audit--story-compilation-engine)
8. [API Endpoint Reference](#api-endpoint-reference)
9. [Troubleshooting & FAQs](#troubleshooting--faqs)

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                     Frontend (Next.js 14)                       │
│                     http://localhost:3000                       │
│           (3-Panel UI, Dynamic Modals, Toast Alerts)            │
└────────────────────────────────┬────────────────────────────────┘
                                 │ REST API (Basic Auth)
┌────────────────────────────────▼────────────────────────────────┐
│                    Backend API (FastAPI)                        │
│                     http://localhost:8000                       │
│                                                                 │
│  /api/clients             — Client & Project Workspace Management│
│  /api/rag                 — Document Upload & Vector Search    │
│  /api/projects/checklist  — 30-Item BSA Quality Governance      │
│  /api/projects/gatekeeper — 4-Pillar Quality Audit Engine       │
│  /api/projects/stories    — Dynamic Multi-Row User Story Engine │
└────────┬───────────────────────┬──────────────────────┬─────────┘
         │                       │                      │
         ▼                       ▼                      ▼
┌─────────────────┐     ┌─────────────────┐    ┌─────────────────┐
│   PostgreSQL    │     │    ChromaDB     │    │     Ollama      │
│   (Relational)  │     │  (Vector RAG)   │    │  (LLM Engine)   │
│   Port: 5432    │     │   Port: 8100    │    │   Port: 11434   │
└─────────────────┘     └─────────────────┘    └─────────────────┘
```

### Key Data Models
* **Client**: Organizational owner containing projects and custom output templates.
* **Project**: Requirements intelligence workspace tracking `phase` (`ingestion`, `boundaries`, `business_rules`, `data_details`, `gatekeeper`, `stories`), `problem_statement`, `project_brief`, and `gatekeeper_audit`.
* **ProjectDocument**: Uploaded RAG source documents (PDF, DOCX, TXT, MD) indexed into ChromaDB.
* **ConversationMessage**: Sequential Q&A chat history pairing AI discovery questions with BA answers.
* **ProjectChecklistItem**: 30 persistent quality items per project across 4 categories with completion status, analyst notes, and verification tracking.
* **UserStory**: Individual user story records containing `story_number` (`US-001`, `US-002`...), `title`, `user_role`, `feature_goal`, `business_value`, `acceptance_criteria` (Gherkin format), and approval `status` (`draft` | `approved`).

---

## Prerequisites & Environment Setup

* **Docker Desktop** or **Podman** with Compose V2
* **Make** (optional, recommended for shortcut targets)
* **8 GB RAM** minimum (Ollama requires ~2 GB for Gemma weights)
* **5 GB disk space** for containers and model storage

### Verification
```bash
docker --version        # Docker version 24+ or Podman 4.5+
docker compose version  # Docker Compose v2
make --version          # GNU Make 4+
```

---

## Getting Started (Docker & Podman)

### 1. Environment Configuration
Copy the example environment file:
```bash
cp .env.example .env
```

Default settings:
```env
BACKEND_PORT=8000
FRONTEND_PORT=3000
POSTGRES_PORT=5432
CHROMADB_PORT=8100
OLLAMA_PORT=11434
OLLAMA_MODEL=gemma4:e2b
DATABASE_URL=postgresql://causeway:causeway_dev@postgres:5432/causeway
```

### 2. Launching via Make or Docker Compose
Production Stack:
```bash
make up
# or
docker compose up -d --build
```

Development Stack (Hot Reload for Frontend & FastAPI):
```bash
make up-dev
# or
docker compose -f docker-compose.yml -f docker-compose.dev.yml up --build
```

Podman Compose Execution:
```bash
podman compose build
podman compose up -d
```

### 3. Accessing Services
* **Frontend Workspace**: [http://localhost:3000](http://localhost:3000)
* **FastAPI OpenAPI Swagger Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
* **ChromaDB Heartbeat**: [http://localhost:8100/api/v1/heartbeat](http://localhost:8100/api/v1/heartbeat)

---

## 3-Panel User Interface Guide

### Panel 1: Context & RAG Source Documents (Left - 25%)
1. **Client & Project Header**: Displays active organizational context and project title.
2. **Problem Statement & Solution Brief**: Inline editable text cards (`✏️`) allowing BAs to document high-level background context.
3. **Interactive Drag & Drop Upload Zone**:
   - Supports `.pdf`, `.docx`, `.txt`, and `.md` files.
   - Interactive drag-over visual animation. Prevents accidental browser file opening.
4. **Indexed Documents Table**: Shows file type badges, chunk counts, and single-click trash delete (`🗑️`) with confirmation modals.

### Panel 2: Discovery Feed & BSA Governance (Middle - 50%)
* **💬 Discovery Q&A Feed Tab**:
  - Displays chronological AI discovery questions and user answers.
  - Features question editing (`✏️`), answer inline submission/editing (`✏️`), and question node deletion (`🗑️`).
  - **Custom Question Input**: BAs can type and append custom discovery questions.
  - **`✨ Generate Questions`**: Generates 3-5 concise, numbered AI discovery questions. Automatically disabled when there are unanswered questions or when in Gatekeeper/Stories phase (`🔒 Discovery phase complete`).
* **📋 BSA Quality Governance Tab**:
  - Displays 30 persistent quality items categorized into 🎯 Scope & Objectives, 🔌 Data & Integration Architecture, 🛡️ Security & Access Control, and 🎨 UX & Acceptance Criteria.
  - Supports sub-item indentation, note expansion/magnification (`🔎`), note editing (`✏️`), custom requirement verification items (`➕`), and completion checkboxes (`✓`).

### Panel 3: Governance Stepper & User Story Hub (Right - 25%)
1. **Workflow Phase Stepper**: Step 1 to 6 visual indicator with **`✨ Check Readiness`** and **`Next Phase →`** buttons. Automatically collapses once user stories are generated.
2. **Phase 5: Gatekeeper Audit Card**: Evaluates requirement readiness across 4 pillars. Features an inline audit report viewer and expander (`🔍`).
3. **Phase 6: User Story Compilation Hub**:
   - **Prerequisites Card**: Checks 100% BSA checklist completion and Gatekeeper audit passage.
   - **`✨ Generate User Stories Now`**: Triggers dynamic multi-row story generation.
   - **Story Pill Navigation Bar**: Allows filtering by individual story (`[US-001]`, `[US-002]`...) or viewing all stories (`[📋 View All Stories (8)]`).
   - **Active Story Card**: Displays Role, Goal, Value, and Gherkin Acceptance Criteria with status toggle (`Approved ✓` / `Draft ⚠️`), copy markdown (`📋`), magnifier modal (`🔍`), edit (`✏️`), and delete (`🗑️`).

---

## 6-Phase Workflow Lifecycle

1. **Ingestion**: Select Client/Project and upload initial source documents.
2. **Boundaries**: Clarify user roles, in-scope vs out-of-scope boundaries, and system constraints.
3. **Business Rules**: Define core workflows, validation rules, decision logic, and exception handling.
4. **Data Details**: Specify data entities, mandatory/optional fields, formats, and relationships.
5. **Gatekeeper Audit**: Validate 4 pillars (Actors, Targets, Justification, Constraints).
6. **User Stories**: Compile finalized requirements into individual database story rows.

---

## BSA Quality Governance Checklist

The BSA Quality Governance Checklist enforces rigorous quality standards before user stories can be compiled. It consists of 30 persistent checklist items pre-hydrated for every project:

* **Category 🎯 Scope & Objectives**: Clear problem statement, primary actors defined, explicit in-scope items, documented out-of-scope items, success metrics established, etc.
* **Category 🔌 Data & Integration Architecture**: Data entities mapped, required vs optional fields identified, third-party APIs defined, payload formats specified, error handling approach, etc.
* **Category 🛡️ Security & Access Control**: Authentication mechanisms (Okta OIDC SSO), RBAC roles & permissions, data encryption standards, compliance requirements (GDPR/HIPAA), audit trail requirements, etc.
* **Category 🎨 UX & Acceptance Criteria**: User interaction flows, responsive layout expectations, error messaging guidance, testable Given/When/Then acceptance criteria criteria, etc.

---

## Gatekeeper Audit & Story Compilation Engine

### Gatekeeper 4-Pillar Audit
The Gatekeeper Audit queries Ollama to evaluate project readiness across four mandatory pillars:
1. **ACTORS**: Are all user roles, access boundaries, and SSO personas clearly specified?
2. **FUNCTIONAL TARGETS**: Are main system features and capabilities unambiguously defined?
3. **JUSTIFICATION**: Is the business rationale and problem statement alignment explicit?
4. **CONSTRAINTS**: Are technical, security, compliance, and budget limits documented?

When all 4 pillars pass, `ready_to_advance` returns `true`, enabling Phase 6.

### Dynamic User Story Engine
Upon triggering **`✨ Generate User Stories Now`**, Causeway:
1. Evaluates requirement context, RAG document matches, and analyst notes from the 30-item BSA Checklist.
2. Prompts Ollama to generate a JSON array of stories.
3. Clears any draft stories for the project and creates individual `UserStory` rows in PostgreSQL.
4. Assigns strictly unique IDs (`US-001`, `US-002`, `US-003`...) and formats acceptance criteria as Gherkin Given/When/Then scenarios.

---

## API Endpoint Reference

### Workspace & Projects
* `GET /api/clients/` — List all clients
* `POST /api/clients/` — Create new client
* `POST /api/clients/{c_id}/projects/` — Create new project
* `GET /api/clients/{c_id}/projects/{p_id}` — Get project details

### RAG Document Intelligence
* `POST /api/rag/upload?project_id={p_id}` — Upload and index document
* `GET /api/rag/documents/{p_id}` — List indexed documents for project
* `DELETE /api/rag/documents/{doc_id}?project_id={p_id}` — Delete document and vectors

### Discovery Q&A & Governance
* `GET /api/projects/{p_id}/conversations/` — Get Q&A history
* `POST /api/clients/{c_id}/projects/{p_id}/generate-questions` — Generate 3-5 AI questions
* `POST /api/projects/{p_id}/conversations/` — Submit BA answer
* `GET /api/projects/{p_id}/checklist/` — Get 30-item BSA checklist
* `PATCH /api/projects/{p_id}/checklist/{item_id}` — Update checklist item status/notes
* `POST /api/clients/{c_id}/projects/{p_id}/phase-check` — Evaluate phase readiness
* `PUT /api/clients/{c_id}/projects/{p_id}/advance` — Advance workflow phase
* `POST /api/clients/{c_id}/projects/{p_id}/gatekeeper` — Execute 4-pillar audit
* `POST /api/clients/{c_id}/projects/{p_id}/stories` — Compile user stories into DB
* `GET /api/clients/{c_id}/projects/{p_id}/stories` — Fetch user story items
* `PUT /api/clients/{c_id}/projects/{p_id}/stories/{s_id}` — Update story status/content
* `DELETE /api/clients/{c_id}/projects/{p_id}/stories/{s_id}` — Delete single story / reset

---

## Troubleshooting & FAQs

### Q: Why does Next.js report "Could not find a production build in the .next directory" during Docker/Podman compose?
**Cause**: Mounting local directory `./frontend:/app` over the container's build directory.
**Fix**: Use the updated [docker-compose.yml](file:///Users/peter/source/causeway/docker-compose.yml) (which excludes local host mounting for production containers) or run `make up-dev` for development hot-reloading.

### Q: Why is "Generate Questions" disabled?
**Cause**: Question generation is disabled if there are unanswered questions in the feed OR if the project has reached Phase 5/6 (`gatekeeper` or `stories`) / Gatekeeper Audit has been run.

### Q: How do I reset generated stories?
**Click `Reset Stories`** in the top Story Pill Navigation Bar in Panel 3. This opens a custom confirmation modal and clears stored stories from PostgreSQL so you can re-compile.
