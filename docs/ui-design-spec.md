# Causeway UI Layout & Design Specification

This document provides a comprehensive component-by-component layout specification for building and maintaining the Causeway Web UI.

---

## 🎨 Overall Layout Overview

The Causeway workspace uses a **3-panel desktop layout** with top navigation and live footer bars:

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│ TOP BAR: Client Selector [Team Kittens Can't Type ▾] | Project Selector [Causeway ▾]       │
├──────────────────────────┬───────────────────────────────────────────┬──────────────────────┤
│  LEFT PANEL              │  CENTER PANEL (Tab Switcher)              │  RIGHT PANEL         │
│  (Project Context & RAG) │  [💬 Discovery Q&A] | [📋 BSA Checklist]   │  (Workflow & Audit)  │
│                          │                                           │                      │
│ • Project Header         │ TAB 1: DISCOVERY Q&A                      │ • Phase Stepper (1-6)│
│ • Problem Statement      │ • Active Phase Header & Inline Question   │ • Phase Check Card   │
│ • Project Brief          │   Edit / Delete Controls                  │ • Gatekeeper Audit   │
│ • Uploaded Documents     │ • Q&A Conversation Feed & Answer Input    │ • User Stories View  │
│ • File Upload Dropzone   │ TAB 2: BSA QUALITY GOVERNANCE             │   (Checklist + Audit │
│                          │ • 30 Master Verification Items            │    Prerequisite)     │
│                          │ • Category Filters & Status Toggles       │                      │
│                          │ • Editable Per-Project Verification Notes  │                      │
├──────────────────────────┴───────────────────────────────────────────┴──────────────────────┤
│ FOOTER BAR: Project Phase Stepper Badge | Live BSA Checklist Completion Stats (e.g. 30/30)│
└─────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 📋 Panel 1: Left Panel (Project Context & Documents)

### Purpose
Displays persistent project context (Problem Statement & Brief) and RAG document source files.

### Components & Elements

1. **Client & Project Metadata Header**:
   - **Client Name**: `Team Kittens Can't Type`
   - **Project Name**: `Causeway`
   - **Title**: `AI-Driven Requirements Intelligence Workspace`

2. **Problem Statement Card**:
   - Collapsible card displaying the project's core problem statement text.
   - Edit button (`pencil icon`) allowing instant inline editing of problem statement text.

3. **Project Brief Card**:
   - Collapsible card displaying the project solution brief.
   - Edit button (`pencil icon`) for inline editing.

4. **Uploaded RAG Documents List**:
   - Displays all source files currently indexed in ChromaDB for this project.
   - Each item shows: `Filename`, `File Type Badge (PDF/DOCX/TXT)`, and `Total Chunks Count`.
   - Delete button (`trash icon`) next to files to purge indexed context.

5. **File Upload Dropzone**:
   - Drag & Drop zone supporting `.pdf`, `.docx`, `.txt`, `.md`.
   - Upload Progress bar showing upload status.

---

## 💬 Panel 2: Center Panel (Discovery Q&A & BSA Quality Governance)

### Purpose
Dual-mode workspace allowing Business Analysts (BAs) to navigate between interactive AI Discovery Q&A and the persistent 30-item BSA Quality Checklist.

### Navigation Tab Switcher

Located at the top of the Center Panel:
- **`💬 Discovery Q&A`**: Active conversation feed with unanswered count indicator.
- **`📋 BSA Checklist`**: Quality governance matrix with live completion counter (e.g., `30/30`).

### Components & Elements

#### Tab 1: Discovery Q&A
1. **Phase Header Bar**:
   - Shows current phase badge: `BOUNDARIES (Step 2 of 6)`.
   - Displays unanswered question count indicator: `1 Unanswered Question`.

2. **Q&A Conversation Feed**:
   - **AI Question Bubbles**:
     - Dark slate bubble (`#0F172A`) on the left with phase badge.
     - **Inline Question Edit (`✏️`)**: Edit question text directly in a modal (available in active phase).
     - **Delete Question (`🗑️`)**: Delete unanswered question node.
   - **User Answer Bubbles**:
     - Dark violet bubble (`#1E1B2E`) on the right showing submitted BA answers.
     - **Edit Answer (`✏️ Edit Answer`)**: Modify submitted answer text anytime.

3. **User Answer Input Box**:
   - Multi-line textarea for typing the answer to the active question.
   - **Submit Answer Button** (`Send ↵` or `Ctrl+Enter`).

4. **[Generate Questions] Action Button**:
   - **CRITICAL LOGIC RULE**: Disabled if there are any pending unanswered AI questions in the feed.

#### Tab 2: BSA Quality Governance (Checklist Matrix)
1. **Category Filter Tabs**:
   - Filters 30 items by category: `All`, `🎯 Scope & Objectives`, `👥 User & Persona Modeling`, `⚙️ Functional Requirements`, `🔒 Security & Compliance`, `📊 Data & Analytics`, `⚡ Performance & SLA`.

2. **Checklist Matrix Table**:
   - **Columns**: `Status Toggle (Checkbox)`, `Category`, `Title & Quality Rule`, `Description & Verification Criteria`, `Verification Notes (Editable)`.
   - **Notes Edit Pencil (`✏️`)**: Opens per-project verification note editor modal.
   - **Live Progress Counter**: Updates footer badge in real-time.

---

## ⚡ Panel 3: Right Panel (Workflow Control & Quality Audit)

### Purpose
Tracks phase progression, evaluates readiness, runs 4-pillar Gatekeeper audits, and compiles Gherkin User Stories.

### Components & Elements

1. **Workflow Phase Stepper (1 to 6)**:
   - Visual step tracker:
     - `1. Ingestion`
     - `2. Boundaries`
     - `3. Business Rules`
     - `4. Data Details`
     - `5. Gatekeeper`
     - `6. Stories`

2. **Phase Readiness & Check Card**:
   - `[Check Phase Readiness]` button.
   - Status Indicator: `Incomplete` or `Ready to Advance`.
   - `[Next Phase →]` button (enabled when `ready_to_advance` is `true`).

3. **Gatekeeper Audit Panel (Phase 5)**:
   - Evaluates 4 core requirement pillars: `Actors & Roles`, `Functional Targets`, `Business Justification`, `Constraints`.

4. **User Stories Viewer & Exporter (Phase 6)**:
   - **DUAL PREREQUISITES ENFORCED**: Story compilation requires **BOTH**:
     1. **Checklist Complete (100% / 30 items verified)**.
     2. **Gatekeeper Audit Passed (`ready_to_advance === true`)**.
   - Displays generated Gherkin user story markdown with `📋 Copy Markdown` and `📥 Download .md` buttons.

---

## 🔔 Notification & Toast System

Causeway uses a top-right floating Toast Notification system (`ToastContainer.tsx`) styled with dark glassmorphism:
- **Toast Types**: `error` (🔴), `warning` (⚠️), `success` (🟢), `info` (ℹ️).
- **Rich Error Parsing**: Automatically extracts FastAPI `{"detail": "..."}` or Pydantic validation error lists.
- **Trace Expander**: Includes a **`🔎 View Full Details & Trace`** button on complex backend errors to expand full text in the text modal.

---

## 🔗 Action to Backend API Call Mapping Table

| UI Button / Action | Exact Backend API Call | Request Payload | Response Handling |
|---|---|---|---|
| **Select Client** | `GET /api/clients/` | None | Populates client dropdown. |
| **Select Project** | `GET /api/clients/{client_id}/projects/{project_id}` | None | Populates Title, Problem Statement, Brief, & Phase. |
| **Load Uploaded Docs** | `GET /api/rag/documents/{project_id}` | None | Populates Left Panel file list. |
| **Upload Document** | `POST /api/rag/upload?project_id={id}` | `multipart/form-data` | Refreshes document list on success. |
| **Load Chat History** | `GET /api/projects/{project_id}/conversations/` | None | Renders conversation history bubbles. |
| **Load BSA Checklist** | `GET /api/projects/{project_id}/checklist/` | None | Populates 30 persistent checklist items. |
| **Update Checklist Item** | `PATCH /api/projects/{project_id}/checklist/{item_id}` | `{ completed?, status?, notes? }` | Updates item status & notes in DB and UI. |
| **Checklist Summary** | `GET /api/projects/{project_id}/checklist/summary` | None | Returns completion count & 100% completion boolean. |
| **Generate Questions** | `POST /api/clients/{client_id}/projects/{project_id}/generate-questions` | `{ "user_prompt": "..." }` | Returns generated question & status. |
| **Submit User Answer** | `POST /api/projects/{project_id}/conversations/` | `{ "role": "user", "content": "...", "phase": "..." }` | Appends user message to feed. |
| **Check Phase Readiness** | `POST /api/clients/{client_id}/projects/{project_id}/phase-check` | `{}` | Returns `{ response, ready_to_advance: boolean }`. |
| **Next Phase →** | `PUT /api/clients/{client_id}/projects/{project_id}/advance` | None | Updates project phase in DB and UI. |
| **Run Gatekeeper Audit** | `POST /api/clients/{client_id}/projects/{project_id}/gatekeeper` | `{}` | Returns 4-pillar audit & boolean. |
| **Generate Stories** | `POST /api/clients/{client_id}/projects/{project_id}/stories` | `{}` | Enforces 100% checklist + Gatekeeper audit pass. |
| **Get Saved Stories** | `GET /api/clients/{client_id}/projects/{project_id}/stories` | None | Returns `{ user_stories, generated: bool }`. |
| **Delete Stories** | `DELETE /api/clients/{client_id}/projects/{project_id}/stories` | None | Clears saved user stories from DB. |

---

## 🎯 Summary Rules for UI Developer

1. **Disable `[Generate Questions]`** whenever there is an unanswered question in the feed.
2. **Disable `[Next Phase →]`** until `ready_to_advance === true` from `/phase-check`.
3. **Allow inline editing** of AI question bubbles and user answers.
4. **Enforce Dual Story Prerequisites**: Block story generation unless checklist is 100% complete AND Gatekeeper audit passed.
5. **Surface Real API Errors**: Intercept HTTP error details and display via Causeway Toast notifications.
