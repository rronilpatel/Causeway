# Causeway Workflow & Governance Specification

## Executive Overview

Causeway provides an enterprise-grade, 3-panel requirements intelligence workspace. It guides Business Analysts (BAs) through a structured, 6-phase requirements engineering lifecycle. The system integrates real-time Retrieval-Augmented Generation (RAG), a 30-item BSA Quality Governance Checklist, a 4-Pillar Gatekeeper Audit, and an automated dynamic User Story compilation engine.

---

## 6-Phase Linear Workflow Progression

```
┌──────────────┐   ┌──────────────┐   ┌──────────────┐   ┌──────────────┐   ┌──────────────────┐   ┌──────────────┐
│ 1. INGESTION │──►│2. BOUNDARIES │──►│3. BUSINESS   │──►│4. DATA       │──►│  5. GATEKEEPER   │──►│  6. USER     │
│              │   │              │   │   RULES      │   │   DETAILS    │   │     AUDIT        │   │    STORIES   │
└──────────────┘   └──────────────┘   └──────────────┘   └──────────────┘   └──────────────────┘   └──────────────┘
```

**Direction & Rules**:
- **Forward Progression**: Phases advance strictly step-by-step (`Ingestion` → `Boundaries` → `Business Rules` → `Data Details` → `Gatekeeper Audit` → `User Stories`).
- **Readiness Unlocks**: Phase advancement is unlocked via the **`✨ Check Readiness`** engine when `ready_to_advance` returns `true`.
- **Discovery Lockout**: Once Gatekeeper Audit is run or phase reaches `gatekeeper` / `stories`, question generation is automatically locked (`🔒 Discovery phase complete`).

---

## 3-Panel Workspace UI Layout

```
┌──────────────────────────────────┬──────────────────────────────────┬──────────────────────────────────┐
│   PANEL 1: CONTEXT & RAG (25%)   │   PANEL 2: DISCOVERY & BSA (50%) │   PANEL 3: GOVERNANCE & US (25%) │
├──────────────────────────────────┼──────────────────────────────────┼──────────────────────────────────┤
│ • Active Client & Project Selector│ • Dual-Tab Navigation:            │ • Top Bar: Workflow Stepper      │
│ • Problem Statement (Editable)   │   - 💬 Discovery Q&A Feed        │   (1. Ingestion → 6. User Stories)│
│ • Project Solution Brief (Edit)  │   - 📋 BSA Quality Governance    │   - [✨ Check Readiness]         │
│ • RAG Drag & Drop Upload Zone    │ • Q&A Feed Actions:              │   - [Next Phase →]               │
│   (PDF, DOCX, TXT, MD)           │   - Question Editing (✏️)         │ • Phase 5: Gatekeeper 4-Pillar   │
│ • Indexed Documents Table        │   - Answer Submission & Edit     │   Audit Card ([Run Audit])       │
│   - File type badges & Delete    │   - Question Node Delete (🗑️)    │ • Phase 6: User Story Hub        │
│                                  │   - Custom Question Input (➕)   │   - Dual Prerequisite Guard      │
│                                  │   - [✨ Generate Questions]      │   - [✨ Generate User Stories]   │
│                                  │ • BSA Checklist Actions:         │   - Story Pill Navigation Bar    │
│                                  │   - 30 items across 4 categories │   - Selected Story Card (Gherkin)│
│                                  │   - Indented sub-items & notes   │   - Status Toggle (Approved/Draft)│
│                                  │   - Note Magnifier & Edit        │   - Story Magnifier Modal (🔍)   │
└──────────────────────────────────┴──────────────────────────────────┴──────────────────────────────────┘
```

---

## Phase Specifications & Operating Contracts

### Phase 1: Ingestion
* **Goal**: Select organizational context (Client & Project), define initial Problem Statement & Solution Brief, and upload primary RAG source documents.
* **User Actions**:
  - Select Client and Project via Top Bar header.
  - Edit Problem Statement & Solution Brief in Panel 1.
  - Drag & Drop or upload source files (`.pdf`, `.docx`, `.txt`, `.md`).
* **System Execution**:
  - Ingests and chunks documents into ChromaDB vector store.
  - Auto-hydrates 30 persistent project checklist items into PostgreSQL.
* **Transition**: Click **`Start Requirements`** / **`Next Phase →`** to move to Boundaries.

---

### Phase 2: Boundaries
* **Goal**: Identify primary system actors/roles, explicit in-scope items, out-of-scope boundaries, and technical/compliance constraints.
* **User Actions**:
  - Click **`✨ Generate Questions`** in Panel 2.
  - Submit answers in the discovery feed.
  - Click **`✨ Check Readiness`** in Panel 3.
* **System Execution**:
  - LLM analyzes RAG context + Q&A history to generate 3-5 concise, numbered boundary questions.
  - Evaluates phase completion via `/phase-check`.

---

### Phase 3: Business Rules
* **Goal**: Formulate business processes, workflows, validation logic, decision trees, and exception/error handling.
* **User Actions**:
  - Answer AI discovery questions; add custom BA questions if needed.
  - Check & verify corresponding BSA Checklist items in Panel 2.
* **Transition**: Advance to Data Details upon readiness validation.

---

### Phase 4: Data Details
* **Goal**: Establish data entities, mandatory vs. optional attributes, field format constraints, and entity-relationship models.
* **User Actions**:
  - Complete data model discovery Q&A.
  - Record analyst verification notes on data integration checklist items.
* **Transition**: Advance to Gatekeeper Audit.

---

### Phase 5: Gatekeeper Audit
* **Goal**: Execute a comprehensive 4-Pillar completeness review before story compilation.
* **The 4 Pillars**:
  1. **Actors**: Primary user roles, access boundaries, Okta/OIDC SSO personas.
  2. **Functional Targets**: Core features, explicit scope, system capabilities.
  3. **Justification**: Business value, problem statement alignment, return on investment.
  4. **Constraints**: Non-functional requirements, service mesh, security policies, SLAs.
* **User Actions**:
  - Click **`Run Gatekeeper Audit`** in Panel 3.
  - Review 4-pillar audit report markdown and recommendations.
* **Lockout Rule**: Question generation is locked (`🔒 Discovery phase complete`).

---

### Phase 6: User Stories (Compilation Hub)
* **Goal**: Generate developer-ready Agile user stories with Gherkin acceptance criteria.
* **Prerequisites Guard**:
  - BSA Quality Checklist: 100% verified (30/30 items complete).
  - Gatekeeper 4-Pillar Audit: Passed (`ready_to_advance === true`).
* **User Actions**:
  - Click **`✨ Generate User Stories Now`**.
  - Navigate stories via top Story Pill Navigation (`[US-001]`, `[US-002]`, `[US-003]`, ...).
  - Toggle story approval status (`Approved ✓` / `Draft ⚠️`).
  - Preview formatted story modal (`🔍`), copy markdown (`📋`), edit (`✏️`), or delete (`🗑️`).
  - Export full story suite as JSON (`JSON Export`).

---

## API Action Mapping Table

| UI Action / Component | Backend API Endpoint | Request Payload | Response / System State |
|---|---|---|---|
| Load Workspace Context | `GET /api/clients/`, `GET /api/rag/documents/{p_id}` | None | Hydrates Left Panel & Header |
| Upload Source Document | `POST /api/rag/upload?project_id={p_id}` | `multipart/form-data` | Parses & indexes into ChromaDB |
| Delete Source Document | `DELETE /api/rag/documents/{doc_id}?project_id={p_id}` | None | Removes chunk vectors & DB record |
| Load Discovery Q&A | `GET /api/projects/{p_id}/conversations/` | None | Populates Q&A chat feed |
| Generate Questions | `POST /api/clients/{c_id}/projects/{p_id}/generate-questions` | `{}` | Returns 3-5 numbered AI questions |
| Submit Answer | `POST /api/projects/{p_id}/conversations/` | `{ msg_id, content }` | Appends answer bubble to feed |
| Load BSA Checklist | `GET /api/projects/{p_id}/checklist/` | None | Returns 30 persistent checklist items |
| Update Checklist Item | `PATCH /api/projects/{p_id}/checklist/{item_id}` | `{ completed, notes, status }` | Updates item state & notes in DB |
| Check Phase Readiness | `POST /api/clients/{c_id}/projects/{p_id}/phase-check` | `{}` | Returns `{ ready_to_advance, response }` |
| Advance Phase | `PUT /api/clients/{c_id}/projects/{p_id}/advance` | None | Updates project phase in DB |
| Run Gatekeeper Audit | `POST /api/clients/{c_id}/projects/{p_id}/gatekeeper` | `{}` | Evaluates 4 pillars; saves audit result |
| Generate User Stories | `POST /api/clients/{c_id}/projects/{p_id}/stories` | `{}` | Creates individual `UserStory` rows |
| Get User Stories | `GET /api/clients/{c_id}/projects/{p_id}/stories` | None | Returns `UserStoryItem[]` array |
| Update User Story | `PUT /api/clients/{c_id}/projects/{p_id}/stories/{s_id}` | `{ status, raw_content, title }` | Updates story record in DB |
| Delete Story / Reset | `DELETE /api/clients/{c_id}/projects/{p_id}/stories/{s_id}` | None | Removes single story or resets suite |
