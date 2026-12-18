# Causeway — Future Features & Product Roadmap

Comprehensive feature specification and product roadmap for future Causeway releases.

---

## 🎯 1. Core Transcript Intelligence & Extrapolation

### 1.1 Meeting Transcript Answer Extrapolation
* **Feature**: Automatically evaluate pending discovery questions against newly uploaded meeting transcripts or audio recordings.
* **Mechanism**:
  - When a transcript (or audio transcript log) is ingested in Phase 1 or any active phase, the RAG engine queries all unanswered AI discovery questions.
  - The AI model extrapolates draft answers grounded strictly in transcript quotes, presenting suggested answers to the Business Analyst for 1-click review and approval (`Approve Answer` / `Edit & Approve`).

### 1.2 Unsolicited Q&A Extraction from Transcripts
* **Feature**: Autonomous discovery of implicit requirements, new questions, and stakeholder decisions revealed during meetings.
* **Mechanism**:
  - Scans transcripts for implicit business rules, actor constraints, or open decisions not yet captured in existing Q&A nodes.
  - Generates new paired `(Question, Extrapolated Answer)` nodes tagged with source transcript timestamps and speaker attribution.

---

## 🔐 2. Enterprise Authentication & Fine-Grained RBAC

### 2.1 Identity Management & Single Sign-On (SSO)
* **Feature**: Enterprise OAuth2 / OpenID Connect (OIDC) integration supporting Microsoft Entra ID (Azure AD), Okta, and Google Workspace SSO.
* **Security Guard**:
  - Replaces basic authentication with JWT Bearer Token validation on every API route.

### 2.2 Fine-Grained Resource Access Control (RBAC / ABAC)
* **Feature**: Strict multi-tenant data isolation across Clients, Projects, and User Roles.
* **Role Matrix**:
  - `System Admin`: Global tenant, server, and user management.
  - `Client Admin`: Access restricted strictly to projects belonging to their organization's Client ID.
  - `Business Analyst`: Read/Write access strictly to assigned active projects.
  - `Client Stakeholder`: Read-only review access to Q&A feeds and compiled user story previews.

---

## 🔄 3. 2-Way ALM & Issue Tracker Integrations (Jira, ADO, GitHub)

### 3.1 Bidirectional User Story Synchronization
* **Feature**: Native API connections to Jira Software, Azure DevOps (ADO), and GitHub Issues for direct user story publishing and synchronization.
* **Persistent Mapping Schema**:
  - Database persistence of 3rd-party identifiers on project records and user story items (`jira_issue_key`, `jira_issue_id`, `ado_work_item_id`, `github_issue_number`).
* **Workflow Sync**:
  - **Export**: Push compiled Causeway User Stories with `Given/When/Then` acceptance criteria into Jira/ADO backlog items with 1 click.
  - **Bi-directional Status Sync**: Track status changes (e.g., `In Development`, `Completed`, `Blocked`) in ADO/Jira back to Causeway project dashboards.

---

## 💡 4. Additional Proposed Innovations

### 4.1 Automated Conflict & Ambiguity Detection
* **Feature**: Real-time AI scanning across uploaded documents, meeting logs, and BA answers to flag conflicting business rules or ambiguous terminology before phase advancement.
* **Value**: Prevents contradictory requirements (e.g., Document A specifying "24-hour SLA" vs BA answer specifying "48-hour SLA") from reaching development.

### 4.2 End-to-End Requirement Traceability Matrix (RTM)
* **Feature**: Automatic visual mapping connecting every raw source document chunk ➔ discovery Q&A node ➔ 4-pillar gatekeeper audit item ➔ final compiled user story criterion.
* **Value**: Guarantees complete auditability for compliance-heavy domains (Healthcare, Defense, Fintech).

### 4.3 Versioned Project Snapshots & Visual Diff Viewer
* **Feature**: Automatic project snapshotting at each phase transition boundary.
* **Value**: Side-by-side diff viewer allowing BAs and PMs to track how problem statements, project briefs, and user story drafts evolved over the discovery lifecycle.

### 4.4 Custom Discovery Workflow Templates
* **Feature**: Configurable phase sequences and specialized audit gates tailored to specific industries.
* **Templates**:
  - *Healthcare / HIPAA Audit Template*: Dedicated compliance and PHI data boundary phase.
  - *Fintech Payment Gateway Template*: Dedicated PCI-DSS security and idempotency verification phase.

### 4.5 Multi-Format Technical Artifact Exporters
* **Feature**: Export compiled requirements beyond standard User Stories into developer-ready technical artifacts:
  - **Gherkin / BDD Feature Files** (`.feature` format for Cucumber/Behave testing).
  - **OpenAPI 3.0 / Swagger Draft Schemas** for REST API contracts.
  - **Mermaid.js Entity Relationship Diagrams (ERD)** for database modelers.

### 4.6 Multi-Modal Document & Wireframe Ingestion
* **Feature**: Vision LLM integration for ingesting visual architecture diagrams, BPMN flowchart images, and UI wireframe mocks directly into RAG vector storage.

---

## 🎨 5. Industry & Domain Prompt Template Customizations

### 5.1 Configurable Industry Prompt Profiles
* **Feature**: Allow Client accounts and Business Analysts to select or define custom AI system prompt templates tailored to vertical industry domains (e.g. Healthcare, Fintech & Banking, E-Commerce & Retail, Logistics & Supply Chain, Government & Defense).
* **Mechanism**:
  - Automatically injects domain-specific terminology, regulatory frameworks (HIPAA, PCI-DSS, GDPR, SOX), and mandatory actor archetypes into the AI question generation, gatekeeper quality audit, and story compilation prompts.
  - For example, selecting the *Fintech Profile* forces question generation to automatically probe for transaction idempotency, audit trails, and encryption standard boundaries.

### 5.2 Dynamic Prompt Editor & Template Library
* **Feature**: In-app management console for creating, testing, versioning, and sharing custom prompt templates across projects.
* **Variable Interpolation**: Supports dynamic prompt variables like `{{industry_vertical}}`, `{{regulatory_standard}}`, `{{sla_target}}`, and `{{primary_actors}}`.

---

## 📄 6. RAG Document & Vector Chunk Inspector

### 6.1 Original Source Document Viewer
* **Is it possible?**: **Yes!** Original uploaded files (PDFs, TXT, DOCX, CSV) are stored in project storage.
* **Feature**: In-app document viewer modal allowing Business Analysts and Stakeholders to view, search, and download original source documents directly inside the Causeway workspace.

### 6.2 Vector Chunk & Citation Inspector (ChromaDB Debugger)
* **Feature**: Interactive chunk inspector showing how uploaded documents are chunked, tokenized, and indexed inside ChromaDB.
* **Mechanism**:
  - Displays all extracted text chunks, vector IDs, similarity scores, and metadata (`filename`, `chunk_index`, `page_number`).
  - **Inline Citation Highlights**: When viewing an AI-generated question or user story, clicking a citation link highlights the exact text chunk in the vector store that informed the AI's response.

---

## 🔀 7. Subproject Creation & Scope Splitting Engine

### 7.1 Concept & Hierarchy
* **Feature**: Allow Business Analysts to spin off a child subproject from a parent project to isolate complex subsystems, out-of-scope modules, or future release phases.
* **Database Model**: Parent-child project hierarchy via `parent_project_id` foreign key on `Project` records.
* **Context Inheritance**: Subproject automatically inherits client details and parent document vector references while maintaining its own independent 6-phase discovery lifecycle.

### 7.2 Triggers for Subproject Spin-Off
What can trigger spinning off a subproject?

1. **Phase 2 (Boundaries) Out-of-Scope Demarcation (Manual / Semi-Auto)**:
   - During Phase 2, when explicit boundaries are defined, items tagged as *Out of Scope for Phase 1* feature a 1-click action: `[Spin Off as Subproject]`.
   - Populates the new subproject's initial brief with the out-of-scope boundary requirement.

2. **AI Gatekeeper Complexity Warning (Autonomous Trigger)**:
   - During Phase 5 (Gatekeeper Audit) or Phase 4 (Data Details), the AI engine detects that a specific module (e.g. *Payment Gateway & Billing Engine*, *Legacy ERP Migration*) contains excessive complexity or independent data entities.
   - **AI Prompt Prompt**: *"Warning: Module 'Billing Engine' contains 18+ business rules and 5 isolated entities. Spin off into subproject 'Project Alpha — Billing Subsystem'?"*

3. **Q&A Node Action (Manual Trigger)**:
   - On any Q&A node during discovery, the BA can click `[Branch into Subproject]`.
   - Transfers the selected Q&A node and its child answers as the seed brief for the subproject.

4. **Multi-Release User Story Splitting (Phase 6 Trigger)**:
   - In Phase 6 (User Stories), stories marked for `Release 2` can be bulk-selected and migrated into a dedicated `Release 2` subproject with 1 click.

---

## 🚀 8. Advanced Epic, User Story & BSA Documentation Engine

### 8.1 Automated Business Epic Generation
* **Feature**: Automatically generate a comprehensive Business Epic container in Causeway (and push to Jira/ADO Epics) summarizing the entire project discovery lifecycle.
* **Mechanism**:
  - Compiles **Business Scope**, **Agreements & SLA Commitments**, **Target Timelines**, **Key Contacts & Stakeholders**, **Risks & Vulnerabilities**, **Project Assumptions**, and **Critical Callouts**.
  - Serves as the master parent epic linking all child User Stories, BSA Specs, and QA Test suites.

### 8.2 Intelligent User Story Dependency Recommendations
* **Feature**: Intelligent dependency graph analysis based on defined Gherkin acceptance criteria and entity relationships.
* **Mechanism**:
  - Analyzes prerequisites in `Given/When/Then` steps across all stories (e.g. Story B requiring `Given user authentication token is active` depends on Story A `User Authentication & Token Generation`).
  - Automatically recommends and links parent/child dependencies (`Depends On`, `Blocks`, `Is Blocked By`) during story compilation and pushes relationship links directly into Jira/ADO.

### 8.3 Embedded QA User Story Test Cases & Traceability
* **Feature**: Generate dedicated QA User Stories and embedded test cases to maximize test coverage and traceability.
* **Mechanism**:
  - Automatically generates executable unit, integration, and end-to-end (E2E) test case steps derived directly from story acceptance criteria.
  - Ensures 100% test coverage mapping from requirement ➔ user story ➔ QA test case, exporting as Gherkin `.feature` suites and test management imports (Zephyr, Xray, Azure Test Plans).

### 8.4 Automated BSA Documentation User Story Generation
* **Feature**: Automatically generate and assign a Business Systems Analyst (BSA) user story containing complete supporting technical documentation.
* **Mechanism**:
  - Leverages captured prompt context, discovery transcripts, and 30-item BSA checklists to auto-generate:
    - **Business Requirements Document (BRD)**
    - **High-Level Requirements (HLRs)**
    - **Detailed-Level Requirements (DLRs)**
    - **System & Technical Requirements Specifications**
    - **Data Mapping Artifacts & Entity Models**
  - Streamlines documentation creation, maintaining 100% consistency across project deliverables without manual re-keying.

---

## 📌 Summary Feature Roadmap Matrix

| Feature | Category | Target Release | Key Value |
|---|---|---|---|
| **Transcript Answer Extrapolation** | AI Intelligence | v1.1 | Auto-fills discovery answers from meeting logs |
| **Unsolicited Q&A Extraction** | AI Intelligence | v1.1 | Uncovers implicit requirements & decisions |
| **Industry Prompt Customizations** | AI Customization | v1.1 | Tailors AI discovery to specific vertical domains |
| **RAG Document & Chunk Inspector** | Document Management | v1.1 | Displays full uploaded files & ChromaDB chunk citations |
| **Automated Business Epic Generation** | Backlog Engineering | v1.2 | Generates Epics with scope, contacts, risks & timelines |
| **User Story Dependency Recommendations** | Backlog Engineering | v1.2 | Recommends story dependency links from Gherkin criteria |
| **QA Test Cases & Traceability** | Quality Assurance | v1.2 | Embeds executable QA test cases into user stories |
| **Automated BSA Documentation Story** | BSA Automation | v1.2 | Auto-generates BRDs, HLRs, DLRs & data mapping artifacts |
| **Subproject Spin-Off Engine** | Scope Management | v1.2 | Branches out-of-scope modules into child projects |
| **Jira & ADO 2-Way Sync** | ALM Integration | v1.2 | Synchronizes user stories with backlog tools |
| **Entra ID / OAuth2 SSO & RBAC** | Enterprise Security | v1.2 | Ensures tenant & project data isolation |
| **Conflict & Ambiguity Detection** | AI Quality Gate | v1.3 | Catches contradictory business rules early |
| **Requirement Traceability Matrix** | Auditability | v1.3 | Maps source docs to final user stories |
| **Multi-Format Technical Exporters** | Developer Tooling | v1.4 | Exports Gherkin `.feature` & OpenAPI specs |
| **Vision Wireframe & Diagram Ingestion** | Multi-Modal AI | v1.4 | Converts UI mocks & BPMN charts to context |
