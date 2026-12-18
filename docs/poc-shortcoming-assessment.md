# Causeway — Proof-of-Concept (PoC) Shortcoming Assessment

Technical evaluation and structural gap assessment of the Causeway proof-of-concept codebase, detailing recommended architectural improvements for enterprise production readiness.

---

## 🎯 Executive Overview

This assessment evaluates the current Causeway proof-of-concept (PoC) implementation. While the PoC successfully demonstrates the core 6-phase gated discovery workflow, RAG document ingestion, and automated User Story compilation, moving from PoC to a production-grade enterprise application requires resolving several architectural, state management, database, and AI pipeline shortcomings.

---

## 🖥️ 1. Frontend Architecture & UI/UX Shortcomings

### 1.1 Monolithic Screen Components
* **Issue**: `WorkspaceScreen.tsx` is a ~920-line single-file component handling document uploads, project brief editing, Q&A chat feeds, inline answer inputs, gatekeeper modal renders, user story tables, and round batching logic.
* **Impact**: Unnecessary re-rendering of the entire UI on single answer edits, high maintenance complexity, and difficulty writing component-level unit tests.
* **Remediation**: Decompose `WorkspaceScreen.tsx` into modular sub-components (`BriefEditor`, `DocumentList`, `ConversationFeed`, `QuestionBubble`, `AnswerBubble`, `GatekeeperAuditPanel`, `UserStoryTable`).

### 1.2 Lack of URL Routing & Deep Linking
* **Issue**: Navigation is managed entirely via local React state (`activeScreen`, `selectedClient`, `selectedProject`).
* **Impact**: Page refreshes reset the application back to the home screen. Users cannot bookmark specific projects or use browser Back/Forward navigation buttons.
* **Remediation**: Migrate to Next.js App Router paths (`/clients/[clientId]/projects/[projectId]`) for persistent deep linking.

### 1.3 Blocking Synchronous UI Execution
* **Issue**: Question generation and gatekeeper audits block the UI with a static loading spinner for 10–20 seconds during LLM inference.
* **Impact**: Perceived UI sluggishness during heavy AI tasks.
* **Remediation**: Implement Server-Sent Events (SSE) or WebSockets to stream LLM responses character-by-character in real time.

### 1.4 Absence of Optimistic UI Updates
* **Issue**: All mutations (answer submissions, brief edits, question deletes) await server responses before updating state.
* **Impact**: Noticeable latency on user interactions.
* **Remediation**: Implement optimistic UI state updates with graceful rollback on error.

---

## ⚙️ 2. Backend Architecture & API Shortcomings

### 2.1 Static RAG Query Construction
* **Issue**: Vector retrieval in `ContextAssemblyService` uses a static query: `f"{project.name} {project.phase} requirements"`.
* **Impact**: Vector search ignores recent user discovery answers and specific question context, resulting in lower-precision chunk retrieval from ChromaDB.
* **Remediation**: Construct dynamic RAG queries combining active phase keywords, recent unanswered question context, and BA answer history.

### 2.2 Direct Dependency Instantiation
* **Issue**: `RagService()` and database services are instantiated on-the-fly inside methods (`self.rag = RagService()`) rather than injected.
* **Impact**: Prevents dependency mocking in automated tests and creates duplicate database connection objects.
* **Remediation**: Leverage FastAPI dependency injection (`Depends(get_rag_service)`).

### 2.3 Synchronous Thread-Blocking Inference
* **Issue**: LLM inference calls execute synchronously inside route threads.
* **Impact**: Long-running completions block worker threads, reducing API concurrency under multi-user loads.
* **Remediation**: Offload heavy multi-phase story compilation tasks to FastAPI `BackgroundTasks` or a task queue (`ARQ` / `Celery`).

### 2.4 Lack of Context Compression & Token Safety Guards
* **Issue**: Conversation history is concatenated into prompt context as an unconstrained text block.
* **Impact**: Large project feeds with 30+ Q&As risk exceeding LLM context windows (e.g. 4096 tokens).
* **Remediation**: Implement sliding-window history formatting with tokenizer counting and automatic context compression.

---

## 🗄️ 3. Database Schema & Data Integrity Shortcomings

### 3.1 Missing Database-Level Cascades
* **Issue**: Cascades are defined on the SQLAlchemy ORM layer (`cascade="all, delete-orphan"`), but PostgreSQL table DDL lacks `ON DELETE CASCADE` foreign key clauses.
* **Impact**: Direct DB migrations, raw SQL maintenance, or administrative scripts can create orphaned records.
* **Remediation**: Enforce explicit `ondelete="CASCADE"` constraints in PostgreSQL DDL and Alembic migrations.

### 3.2 String-Based Workflow Phase Typing
* **Issue**: `Project.phase` and `Conversation.phase` are stored as raw `VARCHAR(50)` strings.
* **Impact**: Risk of silent string typos (`"ingestions"`, `"boundary"`) causing runtime logic errors.
* **Remediation**: Enforce strict Python `Enum` typing (`PyEnum(PhaseEnum)`) across SQLAlchemy models and Pydantic schemas.

### 3.3 Absence of Revision History & Audit Logging
* **Issue**: Answer edits and project brief updates overwrite existing records in-place.
* **Impact**: Lack of audit history for compliance and no way to inspect or revert past edits.
* **Remediation**: Implement a `conversation_revisions` table or automated audit logging.

---

## 🧪 4. Testing & Reliability Shortcomings

### 4.1 Lack of Automated Test Suites
* **Issue**: The current repository contains zero automated unit, integration, or end-to-end tests.
* **Impact**: Increased regression risk when refactoring or adding features.
* **Remediation**: Establish a `tests/` suite with `pytest` for backend unit/integration tests and `Playwright` for E2E user flow verification.

---

## 📌 Summary Remediation Roadmap Matrix

| Category | Gap / Shortcoming | Severity | Production Remediation Target |
|---|---|---|---|
| **Frontend** | Monolithic `WorkspaceScreen.tsx` | Medium | Component decomposition into sub-views |
| **Frontend** | Missing URL Routing & Deep Links | Medium | Next.js App Router path implementation |
| **Frontend** | Blocking LLM UI Loading | High | SSE / WebSocket streaming completion |
| **Backend** | Static RAG Vector Query | High | Dynamic context-aware RAG search queries |
| **Backend** | Unconstrained Prompt Context | High | Token counting & sliding-window context compression |
| **Backend** | Synchronous Thread Execution | Medium | Background task queue for multi-story compilation |
| **Database** | Missing DB-Level FK Cascades | High | Add `ON DELETE CASCADE` DDL constraints |
| **Database** | String Phase Typing | Medium | Enforce Python `PhaseEnum` in ORM models |
| **Database** | Missing Revision History | Low | Implement `conversation_revisions` audit log |
| **Testing** | Zero Automated Test Suite | Critical | Add `pytest` backend and `Playwright` E2E suites |
