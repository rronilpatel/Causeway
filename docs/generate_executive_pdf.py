import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether

def build_executive_pdf(output_path="docs/executive-brief-and-production-roadmap.pdf"):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
    )
    story = []

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=22,
        leading=26,
        textColor=colors.HexColor("#0F172A"),
        alignment=0,
        spaceAfter=6,
    )

    subtitle_style = ParagraphStyle(
        "DocSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=11,
        leading=15,
        textColor=colors.HexColor("#475569"),
        spaceAfter=14,
    )

    h1_style = ParagraphStyle(
        "Heading1_Custom",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=14,
        leading=18,
        textColor=colors.HexColor("#0F172A"),
        spaceBefore=14,
        spaceAfter=8,
    )

    h2_style = ParagraphStyle(
        "Heading2_Custom",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=11.5,
        leading=15,
        textColor=colors.HexColor("#2563EB"),
        spaceBefore=10,
        spaceAfter=6,
    )

    body_style = ParagraphStyle(
        "Body_Custom",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor("#334155"),
        spaceAfter=6,
    )

    bullet_style = ParagraphStyle(
        "Bullet_Custom",
        parent=body_style,
        leftIndent=12,
        spaceAfter=4,
    )

    code_style = ParagraphStyle(
        "Code_Custom",
        parent=styles["Code"],
        fontName="Courier",
        fontSize=8,
        leading=10.5,
        textColor=colors.HexColor("#0F172A"),
        spaceAfter=4,
    )

    tbl_header_style = ParagraphStyle(
        "TblHeader",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.5,
        leading=11,
        textColor=colors.white,
    )

    tbl_cell_style = ParagraphStyle(
        "TblCell",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#1E293B"),
    )

    tbl_cell_bold = ParagraphStyle(
        "TblCellBold",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#0F172A"),
    )

    # Document Header
    story.append(Paragraph("Causeway — Executive Brief & Production Readiness Roadmap", title_style))
    story.append(Paragraph("Project Scope, Enterprise Azure Architecture, Microsoft Entra ID Authentication, & ADO Integration.", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#2563EB"), spaceAfter=12))

    # Executive Overview
    story.append(Paragraph("1. Executive Overview", h1_style))
    story.append(Paragraph(
        "<b>Causeway</b> is an AI-driven requirements intelligence engine designed to eliminate the costly communication gap between non-technical business stakeholders and software engineering teams. By structuring discovery into a strict, phase-gated workflow, Causeway extracts actionable technical specifications, business rules, entity models, and user stories from conversational meeting transcripts, project briefs, and stakeholder Q&A.",
        body_style
    ))
    story.append(Spacer(1, 6))

    # Section 1: IS and IS NOT
    story.append(Paragraph("2. Project Scope: What Causeway IS and IS NOT", h1_style))
    
    story.append(Paragraph("What Causeway IS", h2_style))
    story.append(Paragraph("• <b>Phase-Gated Discovery Engine:</b> Operates on a sequential 6-step workflow (Ingestion ➔ Boundaries ➔ Business Rules ➔ Data Details ➔ Gatekeeper ➔ Stories) to ensure complete requirements capture.", bullet_style))
    story.append(Paragraph("• <b>RAG-Augmented Business Analyst:</b> Ingests multi-page transcripts, PRDs, and documents into ChromaDB vector storage, constructing grounded questions and user story acceptance criteria.", bullet_style))
    story.append(Paragraph("• <b>Objective Quality Gatekeeper:</b> Enforces 4-pillar quality checks (Actors, Functional Targets, Justification, Constraints) with explicit boolean flags (<code>ready_to_advance: true/false</code>).", bullet_style))
    story.append(Paragraph("• <b>Standardized Requirements Compiler:</b> Compiles raw conversation histories and documents into structured User Stories with <code>Given/When/Then</code> acceptance criteria.", bullet_style))

    story.append(Paragraph("What Causeway IS NOT", h2_style))
    story.append(Paragraph("• <b>NOT an Unbounded AI Chatbot:</b> AI completions are strictly bounded to active project phases, prompt templates, and ingested project context.", bullet_style))
    story.append(Paragraph("• <b>NOT a Code Generator or Jira Replacement:</b> It outputs high-fidelity technical specs and backlog items, not production code.", bullet_style))
    story.append(Paragraph("• <b>NOT a Multi-Tenant SaaS (In Current POC State):</b> The current POC build uses single-tenant basic authentication and local CPU inference.", bullet_style))
    story.append(Spacer(1, 10))

    # Section 2: Production Readiness Roadmap
    story.append(Paragraph("3. Production Readiness Roadmap: Enterprise Azure Deployment", h1_style))
    
    # Entra ID + RBAC
    story.append(Paragraph("A. Identity & Resource-Based Authorization (Microsoft Entra ID + RBAC)", h2_style))
    story.append(Paragraph("• <b>Microsoft Entra ID (Azure AD) SSO:</b> Replace HTTP basic auth with OAuth 2.0 / OIDC signed JWT Bearer Tokens.", bullet_style))
    story.append(Paragraph("• <b>Fine-Grained Per-Endpoint Resource Permissions:</b> An authenticated user with access to <code>GET /api/projects</code> is <b>NOT</b> granted default access to read or modify all clients or projects.", bullet_style))
    story.append(Paragraph("• <b>FastAPI Resource Security Guard:</b> Every request evaluates <code>verify_resource_permission(user, client_id, project_id, required_permission)</code>.", bullet_style))
    story.append(Paragraph("• <b>Role Hierarchy:</b> SystemAdmin (Global), ClientAdmin (Client Scope), BusinessAnalyst (Project Read/Write), Auditor (Read-Only).", bullet_style))

    # Infrastructure
    story.append(Paragraph("B. Enterprise Azure Cloud Infrastructure", h2_style))
    story.append(Paragraph("• <b>Hosting:</b> Azure Container Apps (ACA) or Azure Kubernetes Service (AKS) behind Azure Application Gateway with WAF & TLS termination.", bullet_style))
    story.append(Paragraph("• <b>Data & Vectors:</b> Azure Database for PostgreSQL (Flexible Server + HA) & Azure AI Search / Managed Vector DB with document security filters.", bullet_style))
    story.append(Paragraph("• <b>LLM Engine:</b> Upgrade from local CPU Ollama to Azure OpenAI Service (GPT-4o) or Azure ML Dedicated GPU Endpoints for low-latency inference.", bullet_style))

    # ADO Integration
    story.append(Paragraph("C. Azure DevOps (ADO) Integration & CI/CD", h2_style))
    story.append(Paragraph("• <b>ADO Work Item Linkage:</b> Native integration with Azure DevOps REST API (<code>azure-devops</code> SDK) to push generated User Stories directly into ADO Backlogs as Epics, Features, and Tasks.", bullet_style))
    story.append(Paragraph("• <b>Automated CI/CD Pipelines:</b> Azure Pipelines for automated linting, pytest suites, Trivy container security scans, and zero-downtime AKS deployments.", bullet_style))
    story.append(Spacer(1, 10))

    # Section 3: Summary Comparison Table
    story.append(Paragraph("4. Summary Production Readiness Matrix", h1_style))
    
    table_data = [
        [Paragraph("Capability Category", tbl_header_style), Paragraph("Proof of Concept (Current)", tbl_header_style), Paragraph("Target Production Architecture (Azure)", tbl_header_style)],
        [Paragraph("Authentication", tbl_cell_bold), Paragraph("HTTP Basic Auth", tbl_cell_style), Paragraph("Microsoft Entra ID (OIDC / OAuth 2.0 JWT)", tbl_cell_style)],
        [Paragraph("Authorization", tbl_cell_bold), Paragraph("Global access once authenticated", tbl_cell_style), Paragraph("Per-endpoint & per-resource RBAC (Client/Project isolation)", tbl_cell_style)],
        [Paragraph("Database", tbl_cell_bold), Paragraph("PostgreSQL Container", tbl_cell_style), Paragraph("Azure Database for PostgreSQL (Flexible Server + HA)", tbl_cell_style)],
        [Paragraph("RAG Vector Storage", tbl_cell_bold), Paragraph("Local ChromaDB Container", tbl_cell_style), Paragraph("Azure AI Search / Managed Vector DB with Security Filters", tbl_cell_style)],
        [Paragraph("LLM Inference", tbl_cell_bold), Paragraph("Ollama on Local CPU", tbl_cell_style), Paragraph("Azure OpenAI Service / Azure ML GPU Endpoints", tbl_cell_style)],
        [Paragraph("Backlog Output", tbl_cell_bold), Paragraph("Markdown & JSON Export", tbl_cell_style), Paragraph("Native Azure DevOps (ADO) Work Item Integration", tbl_cell_style)],
        [Paragraph("Deployment & CI/CD", tbl_cell_bold), Paragraph("Local Docker / NodePort", tbl_cell_style), Paragraph("Azure Pipelines + ACR + AKS / Container Apps", tbl_cell_style)],
    ]

    matrix_table = Table(table_data, colWidths=[120, 180, 230])
    matrix_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E293B")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('PADDING', (0,0), (-1,-1), 5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(matrix_table)

    doc.build(story)
    print(f"Successfully generated PDF: {output_path}")

if __name__ == "__main__":
    build_executive_pdf()
