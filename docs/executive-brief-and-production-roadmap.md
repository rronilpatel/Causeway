# Causeway — Executive Brief & Production Readiness Roadmap

## 🎯 Executive Overview

**Causeway** is an AI-driven requirements intelligence engine designed to eliminate the costly communication gap between non-technical business stakeholders and software engineering teams. By structuring discovery into a strict, phase-gated workflow, Causeway extracts actionable technical specifications, business rules, entity models, and user stories from conversational meeting transcripts, project briefs, and stakeholder Q&A.

---

## 📌 1. Project Scope: What Causeway IS and IS NOT

### What Causeway IS
* **A Phase-Gated Discovery Engine**: Operates on a sequential 6-step workflow (`Ingestion` ➔ `Boundaries` ➔ `Business Rules` ➔ `Data Details` ➔ `Gatekeeper` ➔ `Stories`) to ensure complete requirements capture.
* **A RAG-Augmented Business Analyst**: Ingests multi-page meeting transcripts, PRDs, and spreadsheets into vector storage, retrieving relevant context to construct grounded questions and user story acceptance criteria.
* **An Objective Quality Gatekeeper**: Enforces 4-pillar quality checks (`Actors & Roles`, `Functional Targets`, `Business Justification`, `Constraints`) with clean boolean readiness flags (`ready_to_advance: true/false`) to prevent premature project kickoff.
* **A Standardized Requirements Compiler**: Compiles raw conversation histories and ingested source documents into structured User Stories (`As a... I want... So that...`) with `Given/When/Then` acceptance criteria.

### What Causeway IS NOT
* **NOT an Unbounded AI Chatbot**: Causeway does not operate as a generic conversational bot. AI completions are strictly bounded to the active project phase, prompt templates, and ingested project context.
* **NOT a Code Generator or Backlog Replacement**: Causeway does not generate application source code or replace project management tools. It outputs high-fidelity technical specs for developers and backlog items for management systems.
* **NOT a Multi-Tenant Production System (In Current POC State)**: In its current proof-of-concept build, Causeway uses single-tenant basic authentication and local CPU inference.

---

## 🛡️ 2. Production Readiness Roadmap: Enterprise Azure Deployment

Transitioning Causeway from Proof-of-Concept to an Enterprise-Grade Production Application in Microsoft Azure involves 3 key pillars: Identity & Authorization, Cloud Infrastructure, and Azure DevOps Integration.

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│ ENTERPRISE ARCHITECTURE                                                                     │
├─────────────────────────────────────────────────────────────────────────────────────────────┤
│  AZURE FRONT DOOR / APPLICATION GATEWAY (WAF + TLS)                                         │
│     │                                                                                       │
│     ▼                                                                                       │
│  AZURE KUBERNETES SERVICE (AKS) / CONTAINER APPS                                            │
│  ┌───────────────────────────────────────────────────────────────────────────────────────┐  │
│  │ FastAPI Backend Pods                                                                  │  │
│  │ • Microsoft Entra ID JWT Bearer Auth Guard                                            │  │
│  │ • Fine-Grained Resource Permissions (User ➔ Client ➔ Project Authorization)           │  │
│  └───────────────────────────────────────────────────────────────────────────────────────┘  │
│     │                                 │                                │                    │
│     ▼                                 ▼                                ▼                    │
│  AZURE DATABASE FOR POSTGRESQL   AZURE AI SEARCH / VECTOR DB    AZURE OPENAI SERVICE / GPU   │
│  (Client, Project, Q&A DB)       (RAG Document Storage)         (Low-Latency LLM Inference)  │
└─────────────────────────────────────────────────────────────────────────────────────────────┘
```

### A. Identity & Resource-Based Authorization (Entra ID + Fine-Grained RBAC)

To achieve enterprise security, authentication and authorization must move beyond binary login checks:

1. **Microsoft Entra ID (Azure AD) Single Sign-On (SSO)**:
   - Replace basic authentication with OAuth 2.0 / OpenID Connect (OIDC) via Microsoft Entra ID.
   - All client and frontend requests must carry a signed Entra ID JWT Bearer Token.

2. **Fine-Grained Per-Endpoint Resource Permissions (RBAC + ABAC)**:
   - **Strict Policy**: An authenticated user who can access `GET /api/projects` is **NOT** granted default access to read or modify all clients or projects.
   - **Enforcement Mechanism**: Every FastAPI endpoint will inject a resource permission guard dependency (`Security(get_project_access_guard)`):
     ```python
     @router.get("/clients/{client_id}/projects/{project_id}")
     async def get_project(
         client_id: UUID,
         project_id: UUID,
         current_user: User = Depends(get_current_active_user),
         db: Session = Depends(get_db)
     ):
         # Explicitly verify user has explicit Read permission on this specific client & project
         verify_resource_permission(
             user=current_user,
             client_id=client_id,
             project_id=project_id,
             permission="project:read"
         )
     ```
   - **Role Hierarchy**:
     * `SystemAdmin`: Global system management.
     * `ClientAdmin`: Access restricted strictly to projects belonging to their Client ID.
     * `BusinessAnalyst`: Read/Write access strictly to assigned Project IDs.
     * `Auditor / Executive`: Read-only access strictly to specific assigned project outputs.

---

### B. Enterprise Azure Cloud Infrastructure

1. **Hosting & Application Delivery**:
   - **Azure Container Apps (ACA)** or **Azure Kubernetes Service (AKS)** for autoscaling containerized workloads.
   - **Azure Application Gateway with WAF (Web Application Firewall)** for TLS termination, DDoS defense, and path-based routing.

2. **Data & Vector Storage**:
   - **Azure Database for PostgreSQL (Flexible Server)** with Private Endpoints, automatic encryption at rest, and high availability (HA).
   - **Azure AI Search (Cognitive Search)** or **Managed ChromaDB/pgvector** for enterprise RAG vector search with document-level security filters.

3. **Enterprise LLM Engine**:
   - Upgrade from local CPU Ollama to **Azure OpenAI Service** (GPT-4o / GPT-4o-mini) or **Azure ML GPU Inference Endpoints** (Dedicated L4/A100 GPUs) to achieve sub-second response times and high concurrency.

---

### C. Azure DevOps (ADO) Backlog Integration & CI/CD

1. **Native Azure DevOps Work Item Push**:
   - Integrate the Azure DevOps Python SDK (`azure-devops`).
   - Allow BAs to export approved User Stories directly into ADO Backlogs as **User Stories**, **Epics**, **Features**, and **Tasks**, populated with Acceptance Criteria and Priority tags.

2. **Automated CI/CD Pipelines (`azure-pipelines.yml`)**:
   - **Continuous Integration (CI)**:
     - Automated code formatting (`ruff`), type checking (`mypy`), and test suite execution (`pytest`).
     - Docker vulnerability scanning (`Trivy` / Azure Defender for Containers).
     - Automated image publishing to **Azure Container Registry (ACR)**.
   - **Continuous Deployment (CD)**:
     - Automated Bicep / Terraform infrastructure deployment.
     - Zero-downtime rolling deployments to AKS / Container Apps with automated DB migration steps (`alembic upgrade head`).

---

## 📋 Summary Production Readiness Checklist

| Category | Proof of Concept (Current) | Production Target (Azure) |
|---|---|---|
| **Authentication** | HTTP Basic Auth | Microsoft Entra ID (OIDC / OAuth 2.0 JWT) |
| **Authorization** | Global access once authenticated | Per-endpoint & per-resource RBAC (Client/Project isolation) |
| **Database** | PostgreSQL Container | Azure Database for PostgreSQL (Flexible Server + HA) |
| **RAG Vector Search** | Local ChromaDB | Azure AI Search / Managed Vector DB with Security Filters |
| **LLM Inference** | Ollama on Local CPU | Azure OpenAI Service / Azure ML GPU Endpoints |
| **Backlog Output** | Markdown Export | Native Azure DevOps (ADO) Work Item Integration |
| **Deployment & CI/CD** | Local Docker / NodePort | Azure Pipelines + ACR + AKS / Container Apps |
