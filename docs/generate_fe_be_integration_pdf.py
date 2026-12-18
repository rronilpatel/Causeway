import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether, Preformatted

def build_fe_be_integration_pdf(output_path="docs/fe-be-integration-guide.pdf"):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36,
    )
    story = []

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=20,
        leading=24,
        textColor=colors.HexColor("#0F172A"),
        alignment=0,
        spaceAfter=4,
    )

    subtitle_style = ParagraphStyle(
        "DocSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor("#475569"),
        spaceAfter=12,
    )

    h1_style = ParagraphStyle(
        "Heading1_Custom",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=13,
        leading=16,
        textColor=colors.HexColor("#0F172A"),
        spaceBefore=12,
        spaceAfter=6,
    )

    h2_style = ParagraphStyle(
        "Heading2_Custom",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=14,
        textColor=colors.HexColor("#2563EB"),
        spaceBefore=10,
        spaceAfter=4,
    )

    body_style = ParagraphStyle(
        "Body_Custom",
        parent=styles["Normal"],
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
        parent=styles["Normal"],
        fontName="Courier",
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor("#0F172A"),
        backColor=colors.HexColor("#F1F5F9"),
        borderColor=colors.HexColor("#CBD5E1"),
        borderWidth=0.5,
        borderPadding=6,
        spaceAfter=8,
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
        leading=10.5,
        textColor=colors.HexColor("#1E293B"),
    )

    tbl_cell_code = ParagraphStyle(
        "TblCellCode",
        parent=styles["Normal"],
        fontName="Courier-Bold",
        fontSize=7.5,
        leading=9.5,
        textColor=colors.HexColor("#B91C1C"),
    )

    # Document Header
    story.append(Paragraph("Causeway — Frontend & Backend Integration Guide", title_style))
    story.append(Paragraph("Technical Interface Specification & Integration Architecture Guide", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#E31937"), spaceAfter=10))

    # Overview & Architecture
    story.append(Paragraph("1. System Overview & Architecture", h1_style))
    story.append(Paragraph("Causeway guides Business Analysts (BAs) through a structured multi-phase requirements discovery workflow. The system architecture combines:", body_style))
    story.append(Paragraph("• <b>FastAPI Backend</b>: Manages project state, conversation history, document RAG indexing, prompt assembly, and AI inference.", bullet_style))
    story.append(Paragraph("• <b>Next.js Frontend</b>: Provides a 3-panel phase-aware UI, chat interaction panel, document upload interface, phase indicators, and user story export tools.", bullet_style))
    story.append(Paragraph("• <b>Project Context & Briefs</b>: Persistent problem statements and briefs injected into every AI prompt across all phases.", bullet_style))
    story.append(Paragraph("• <b>Checklist-Aware Context Assembly</b>: Dynamically injects pending phase checklist targets into discovery prompts and full 30-item matrices into story compilation prompts.", bullet_style))
    story.append(Spacer(1, 8))

    # Workflow State Machine
    story.append(Paragraph("2. Workflow State Machine & Phases", h1_style))
    story.append(Paragraph("<b>Linear Phase Flow:</b> <code>INGESTION</code> ──► <code>BOUNDARIES</code> ──► <code>BUSINESS_RULES</code> ──► <code>DATA_DETAILS</code> ──► <code>GATEKEEPER</code> ──► <code>STORIES</code>", body_style))
    story.append(Spacer(1, 4))

    phase_tbl_data = [
        [Paragraph("Phase Key", tbl_header_style), Paragraph("Step", tbl_header_style), Paragraph("Primary Objective", tbl_header_style), Paragraph("Primary API Endpoints", tbl_header_style)],
        [Paragraph("ingestion", tbl_cell_code), Paragraph("1", tbl_cell_style), Paragraph("Collect source material (briefs, specs, transcripts)", tbl_cell_style), Paragraph("GET/POST /api/rag/documents/{id}", tbl_cell_code)],
        [Paragraph("boundaries", tbl_cell_code), Paragraph("2", tbl_cell_style), Paragraph("Define scope, actors/roles, and constraints", tbl_cell_style), Paragraph("POST /generate-questions, /conversations/", tbl_cell_code)],
        [Paragraph("business_rules", tbl_cell_code), Paragraph("3", tbl_cell_style), Paragraph("Define logic, workflows, and exception rules", tbl_cell_style), Paragraph("POST /generate-questions, /conversations/", tbl_cell_code)],
        [Paragraph("data_details", tbl_cell_code), Paragraph("4", tbl_cell_style), Paragraph("Define entities, fields, data types, and SLAs", tbl_cell_style), Paragraph("POST /generate-questions, /conversations/", tbl_cell_code)],
        [Paragraph("gatekeeper", tbl_cell_code), Paragraph("5", tbl_cell_style), Paragraph("Audit completeness across 4 requirement pillars", tbl_cell_style), Paragraph("POST /gatekeeper", tbl_cell_code)],
        [Paragraph("stories", tbl_cell_code), Paragraph("6", tbl_cell_style), Paragraph("Compile user stories (Requires 100% Checklist + Gatekeeper)", tbl_cell_style), Paragraph("POST /stories", tbl_cell_code)],
    ]
    phase_tbl = Table(phase_tbl_data, colWidths=[80, 30, 230, 200])
    phase_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0F172A")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(phase_tbl)
    story.append(Spacer(1, 10))

    # Category to Phase Mapping
    story.append(Paragraph("3. Category-to-Phase Checklist Mapping", h1_style))
    story.append(Paragraph("To ensure prompt injection targets the exact quality criteria for each phase, checklist categories map to discovery phases as follows:", body_style))
    
    cat_tbl_data = [
        [Paragraph("Discovery Phase", tbl_header_style), Paragraph("Mapped Checklist Categories", tbl_header_style), Paragraph("AI Prompt Focus", tbl_header_style)],
        [Paragraph("Phase 2: Boundaries", tbl_cell_style), Paragraph("Scope & Objectives, User & Persona Modeling", tbl_cell_style), Paragraph("In-scope vs out-of-scope boundaries, primary & secondary user personas", tbl_cell_style)],
        [Paragraph("Phase 3: Business Rules", tbl_cell_style), Paragraph("Functional Requirements, Security & Compliance", tbl_cell_style), Paragraph("Business decision rules, workflow exceptions, role authorization, compliance", tbl_cell_style)],
        [Paragraph("Phase 4: Data Details", tbl_cell_style), Paragraph("Data & Analytics, Performance & SLA", tbl_cell_style), Paragraph("Entity fields, validation constraints, audit logs, SLA latencies, reporting", tbl_cell_style)],
    ]
    cat_tbl = Table(cat_tbl_data, colWidths=[110, 180, 250])
    cat_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E293B")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(cat_tbl)
    story.append(Spacer(1, 10))

    # API Reference Table
    story.append(Paragraph("4. Complete API Reference Table", h1_style))
    
    api_tbl_data = [
        [Paragraph("Method", tbl_header_style), Paragraph("Endpoint Path", tbl_header_style), Paragraph("Description", tbl_header_style), Paragraph("Auth", tbl_header_style)],
        [Paragraph("GET", tbl_cell_style), Paragraph("/api/prompts/", tbl_cell_code), Paragraph("List all phase prompt templates", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("POST", tbl_cell_style), Paragraph("/api/clients/", tbl_cell_code), Paragraph("Create a new client profile", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("POST", tbl_cell_style), Paragraph("/api/clients/{c_id}/projects/", tbl_cell_code), Paragraph("Create a new project with problem statement & brief", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("GET", tbl_cell_style), Paragraph("/api/clients/{c_id}/projects/{p_id}", tbl_cell_code), Paragraph("Get project details, status, & phase", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("PUT", tbl_cell_style), Paragraph("/api/clients/{c_id}/projects/{p_id}/advance", tbl_cell_code), Paragraph("Advance project to next workflow phase", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("GET", tbl_cell_style), Paragraph("/api/projects/{p_id}/checklist/", tbl_cell_code), Paragraph("Fetch persistent 30 BSA checklist items for project", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("PATCH", tbl_cell_style), Paragraph("/api/projects/{p_id}/checklist/{item_id}", tbl_cell_code), Paragraph("Update item completion, status, or verification notes", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("GET", tbl_cell_style), Paragraph("/api/projects/{p_id}/checklist/summary", tbl_cell_code), Paragraph("Get completion percentage & 100% complete boolean", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("POST", tbl_cell_style), Paragraph("/api/rag/upload?project_id={id}", tbl_cell_code), Paragraph("Upload source document for RAG vector indexing", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("POST", tbl_cell_style), Paragraph(".../projects/{p_id}/generate-questions", tbl_cell_code), Paragraph("Generate AI discovery questions with prompt injection", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("POST", tbl_cell_style), Paragraph(".../projects/{p_id}/phase-check", tbl_cell_code), Paragraph("Evaluate current phase completion criteria", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("POST", tbl_cell_style), Paragraph(".../projects/{p_id}/gatekeeper", tbl_cell_code), Paragraph("Run 4-pillar quality gatekeeper audit and persist result", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("GET", tbl_cell_style), Paragraph(".../projects/{p_id}/gatekeeper", tbl_cell_code), Paragraph("Fetch persisted Gatekeeper audit report & pass status", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("DELETE", tbl_cell_style), Paragraph(".../projects/{p_id}/gatekeeper", tbl_cell_code), Paragraph("Clear persisted Gatekeeper audit report", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("POST", tbl_cell_style), Paragraph(".../projects/{p_id}/stories", tbl_cell_code), Paragraph("Compile User Stories into individual DB rows (Requires 100% Checklist + Gatekeeper)", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("GET", tbl_cell_style), Paragraph(".../projects/{p_id}/stories", tbl_cell_code), Paragraph("Fetch all compiled individual user story rows", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("PUT", tbl_cell_style), Paragraph(".../projects/{p_id}/stories/{s_id}", tbl_cell_code), Paragraph("Update individual user story record (title, criteria, status)", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("DELETE", tbl_cell_style), Paragraph(".../projects/{p_id}/stories/{s_id}", tbl_cell_code), Paragraph("Delete individual user story record from database", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
        [Paragraph("GET", tbl_cell_style), Paragraph("/api/projects/{p_id}/conversations/", tbl_cell_code), Paragraph("Get full Q&A conversation history", tbl_cell_style), Paragraph("Basic Auth", tbl_cell_style)],
    ]

    api_tbl = Table(api_tbl_data, colWidths=[45, 175, 265, 55])
    api_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0F172A")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(api_tbl)
    story.append(Spacer(1, 10))

    # Error Handling & Toast Contract
    story.append(Paragraph("5. Error Response Contract & Toast System Integration", h1_style))
    story.append(Paragraph("When an API call returns a non-2xx response, the API client automatically extracts the error payload formatted as <code>{'detail': '...'}</code> or a FastAPI validation array <code>{'detail': [{'loc': [...], 'msg': '...'}]}</code>.", body_style))
    story.append(Paragraph("The frontend interceptor surfaces these exact backend messages via the Causeway Toast Notification System (`ToastContainer.tsx`), featuring dark glassmorphism cards and a <code>🔎 View Full Details & Trace</code> expander button for long error tracebacks.", body_style))

    doc.build(story)
    print(f"Successfully generated PDF: {output_path}")

if __name__ == "__main__":
    build_fe_be_integration_pdf()
