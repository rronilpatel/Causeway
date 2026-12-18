import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether

def build_ui_spec_pdf(output_path="docs/ui-design-spec.pdf"):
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
        fontSize=24,
        leading=28,
        textColor=colors.HexColor("#1E293B"),
        alignment=0,
        spaceAfter=6,
    )

    subtitle_style = ParagraphStyle(
        "DocSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=12,
        leading=16,
        textColor=colors.HexColor("#64748B"),
        spaceAfter=15,
    )

    h1_style = ParagraphStyle(
        "Heading1_Custom",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=19,
        textColor=colors.HexColor("#0F172A"),
        spaceBefore=14,
        spaceAfter=8,
    )

    h2_style = ParagraphStyle(
        "Heading2_Custom",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=16,
        textColor=colors.HexColor("#2563EB"),
        spaceBefore=10,
        spaceAfter=6,
    )

    body_style = ParagraphStyle(
        "Body_Custom",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#334155"),
        spaceAfter=6,
    )

    bullet_style = ParagraphStyle(
        "Bullet_Custom",
        parent=body_style,
        leftIndent=15,
        spaceAfter=4,
    )

    code_style = ParagraphStyle(
        "Code_Custom",
        parent=styles["Code"],
        fontName="Courier",
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor("#0F172A"),
        spaceAfter=4,
    )

    tbl_header_style = ParagraphStyle(
        "TblHeader",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9,
        leading=11,
        textColor=colors.white,
    )

    tbl_cell_style = ParagraphStyle(
        "TblCell",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor("#1E293B"),
    )

    tbl_cell_code = ParagraphStyle(
        "TblCellCode",
        parent=styles["Normal"],
        fontName="Courier-Bold",
        fontSize=8,
        leading=10,
        textColor=colors.HexColor("#2563EB"),
    )

    # Document Header
    story.append(Paragraph("Causeway — UI Layout & Design Specification", title_style))
    story.append(Paragraph("A point-by-point component specification & API integration guide for Frontend Designers & Developers.", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#2563EB"), spaceAfter=15))

    # Overall Architecture
    story.append(Paragraph("1. Overall 3-Panel Layout Overview", h1_style))
    story.append(Paragraph("The Causeway workspace uses a 3-panel desktop layout with a top navigation bar (Client & Project selector):", body_style))
    
    diagram_text = (
        "<b>TOP BAR:</b> Client Selector [Team Kittens Can't Type ▾] | Project Selector [Causeway ▾]<br/>"
        "─────────────────────────────────────────────────────────────────────────────────────────────<br/>"
        "<b>LEFT PANEL (Project & RAG)</b> &nbsp;|&nbsp; <b>CENTER PANEL (Conversation)</b> &nbsp;|&nbsp; <b>RIGHT PANEL (Workflow & Audit)</b><br/>"
        "• Client / Project Details &nbsp;&nbsp;&nbsp;&nbsp;|&nbsp; • Active Phase Header &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|&nbsp; • Step Stepper (1-6)<br/>"
        "• Problem Statement & Brief &nbsp;|&nbsp; • Q&amp;A Chat Feed &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|&nbsp; • Phase Check Card<br/>"
        "• Uploaded Document List &nbsp;&nbsp;&nbsp;&nbsp;|&nbsp; • Editable AI Questions &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|&nbsp; • Gatekeeper Audit Checklist<br/>"
        "• File Upload Dropzone &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|&nbsp; • User Answer Box + Generate Btn &nbsp;|&nbsp; • User Stories Viewer / Export"
    )
    diagram_table = Table([[Paragraph(diagram_text, code_style)]], colWidths=[530])
    diagram_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('BORDER', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(diagram_table)
    story.append(Spacer(1, 12))

    # Panel Breakdown
    story.append(Paragraph("2. Component & Element Breakdown", h1_style))

    # Panel 1
    story.append(Paragraph("Panel 1: Left Panel — Project Context & Source Documents", h2_style))
    story.append(Paragraph("• <b>Client & Project Metadata Header:</b> Displays Client Name (<i>Team Kittens Can't Type</i>), Project Name (<i>Causeway</i>), and Subtitle.", bullet_style))
    story.append(Paragraph("• <b>Problem Statement Card:</b> Collapsible container displaying the problem statement text with an inline edit button.", bullet_style))
    story.append(Paragraph("• <b>Project Brief Card:</b> Collapsible container displaying the project brief with an inline edit button.", bullet_style))
    story.append(Paragraph("• <b>Uploaded RAG Documents List:</b> Displays indexed source files with Filename, Doc Type Badge (PDF/DOCX/TXT), Chunk Count, and Delete Button.", bullet_style))
    story.append(Paragraph("• <b>File Upload Dropzone:</b> Drag &amp; drop file uploader supporting .pdf, .docx, .txt, .md with upload progress bar.", bullet_style))
    story.append(Spacer(1, 8))

    # Panel 2
    story.append(Paragraph("Panel 2: Center Panel — Q&A Conversation Feed", h2_style))
    story.append(Paragraph("• <b>Phase Header Bar:</b> Displays current phase badge (e.g. <i>BOUNDARIES - Step 2 of 6</i>) and un-answered question count badge.", bullet_style))
    story.append(Paragraph("• <b>AI Question Bubbles:</b> Light gray bubble on the left. Includes an <b>inline pencil icon</b> allowing the BA to edit/rephrase the question before answering.", bullet_style))
    story.append(Paragraph("• <b>User Answer Bubbles:</b> Primary brand color bubble on the right showing submitted BA answers.", bullet_style))
    story.append(Paragraph("• <b>User Answer Input Box:</b> Multiline textarea for typing the answer to the active question with a Submit Answer button.", bullet_style))
    story.append(Paragraph("• <b>[Generate Questions] Action Button:</b><br/>"
                           "&nbsp;&nbsp;&nbsp;&nbsp;⚠️ <b>CRITICAL LOGIC RULE:</b> The <i>[Generate Questions]</i> button MUST be <b>DISABLED</b> whenever there is an open/unanswered question in the feed! Displays loading skeleton when active.", bullet_style))
    story.append(Spacer(1, 8))

    # Panel 3
    story.append(Paragraph("Panel 3: Right Panel — Workflow Control & Quality Audit", h2_style))
    story.append(Paragraph("• <b>Workflow Stepper (Steps 1 to 6):</b> Visual tracker (1. Ingestion ➔ 2. Boundaries ➔ 3. Business Rules ➔ 4. Data Details ➔ 5. Gatekeeper ➔ 6. Stories).", bullet_style))
    story.append(Paragraph("• <b>Phase Readiness & Check Card:</b><br/>"
                           "&nbsp;&nbsp;&nbsp;&nbsp;• Button: <i>[Check Phase Readiness]</i><br/>"
                           "&nbsp;&nbsp;&nbsp;&nbsp;• Status Badge: 🟢 <b>Ready (ready_to_advance === true)</b> or 🔴 <b>Incomplete (ready_to_advance === false)</b><br/>"
                           "&nbsp;&nbsp;&nbsp;&nbsp;• Action Button: <i>[Next Phase →]</i> (ENABLED ONLY when ready_to_advance is true).", bullet_style))
    story.append(Paragraph("• <b>Gatekeeper Audit Cards (Phase 5):</b> Displays 4-Pillar Quality Status (Actors, Functional Targets, Justification, Constraints).", bullet_style))
    story.append(Paragraph("• <b>User Stories Viewer & Exporter (Phase 6):</b> Displays generated story cards (As a [actor]...) with acceptance criteria and export buttons (Copy Markdown, Download .md).", bullet_style))
    story.append(Spacer(1, 14))

    # API Mapping Table
    story.append(Paragraph("3. Action-to-Backend API Call Mapping Table", h1_style))
    story.append(Paragraph("Map every UI button and action directly to its corresponding backend API endpoint:", body_style))

    table_data = [
        [Paragraph("UI Action / Button", tbl_header_style),
         Paragraph("Backend API Endpoint", tbl_header_style),
         Paragraph("Request Payload", tbl_header_style),
         Paragraph("Key Response Handling", tbl_header_style)],
        
        [Paragraph("Select Client", tbl_cell_style), Paragraph("GET /api/clients/", tbl_cell_code), Paragraph("None", tbl_cell_style), Paragraph("Populates client dropdown", tbl_cell_style)],
        [Paragraph("Select Project", tbl_cell_style), Paragraph("GET /api/clients/{c_id}/projects/{p_id}", tbl_cell_code), Paragraph("None", tbl_cell_style), Paragraph("Populates Title, Brief & Phase", tbl_cell_style)],
        [Paragraph("List RAG Docs", tbl_cell_style), Paragraph("GET /api/rag/documents/{p_id}", tbl_cell_code), Paragraph("None", tbl_cell_style), Paragraph("Populates Left Panel file list", tbl_cell_style)],
        [Paragraph("Upload File", tbl_cell_style), Paragraph("POST /api/rag/upload?project_id={id}", tbl_cell_code), Paragraph("multipart/form-data", tbl_cell_style), Paragraph("Refreshes file list on success", tbl_cell_style)],
        [Paragraph("Load Chat Feed", tbl_cell_style), Paragraph("GET /api/projects/{p_id}/conversations/", tbl_cell_code), Paragraph("None", tbl_cell_style), Paragraph("Renders conversation bubbles", tbl_cell_style)],
        [Paragraph("Load BSA Checklist", tbl_cell_style), Paragraph("GET /api/projects/{p_id}/checklist/", tbl_cell_code), Paragraph("None", tbl_cell_style), Paragraph("Populates 30 persistent checklist items", tbl_cell_style)],
        [Paragraph("Update Checklist Item", tbl_cell_style), Paragraph("PATCH .../checklist/{item_id}", tbl_cell_code), Paragraph("{ completed?, notes? }", tbl_cell_style), Paragraph("Updates status & notes in DB/UI", tbl_cell_style)],
        [Paragraph("Generate Questions", tbl_cell_style), Paragraph("POST .../projects/{p_id}/generate-questions", tbl_cell_code), Paragraph("{ user_prompt? }", tbl_cell_style), Paragraph("Returns response & ready_to_advance", tbl_cell_style)],
        [Paragraph("Submit Answer", tbl_cell_style), Paragraph("POST /api/projects/{p_id}/conversations/", tbl_cell_code), Paragraph("{ role, content, phase }", tbl_cell_style), Paragraph("Appends user answer to feed", tbl_cell_style)],
        [Paragraph("Check Readiness", tbl_cell_style), Paragraph("POST .../projects/{p_id}/phase-check", tbl_cell_code), Paragraph("{}", tbl_cell_style), Paragraph("Returns <b>ready_to_advance: boolean</b>", tbl_cell_style)],
        [Paragraph("Next Phase →", tbl_cell_style), Paragraph("PUT .../projects/{p_id}/advance", tbl_cell_code), Paragraph("None", tbl_cell_style), Paragraph("Updates phase in DB & UI stepper", tbl_cell_style)],
        [Paragraph("Gatekeeper Audit", tbl_cell_style), Paragraph("POST .../projects/{p_id}/gatekeeper", tbl_cell_code), Paragraph("{}", tbl_cell_style), Paragraph("Returns 4-pillar audit & boolean", tbl_cell_style)],
        [Paragraph("Generate Stories", tbl_cell_style), Paragraph("POST .../projects/{p_id}/stories", tbl_cell_code), Paragraph("{}", tbl_cell_style), Paragraph("Requires 100% Checklist + Gatekeeper Pass", tbl_cell_style)],
        [Paragraph("Get Saved Stories", tbl_cell_style), Paragraph("GET .../projects/{p_id}/stories", tbl_cell_code), Paragraph("None", tbl_cell_style), Paragraph("Returns <code>{ user_stories, generated }</code>", tbl_cell_style)],
        [Paragraph("Delete Stories", tbl_cell_style), Paragraph("DELETE .../projects/{p_id}/stories", tbl_cell_code), Paragraph("None", tbl_cell_style), Paragraph("Clears stored user stories in DB", tbl_cell_style)],
    ]

    api_table = Table(table_data, colWidths=[110, 160, 110, 150])
    api_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E293B")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('PADDING', (0,0), (-1,-1), 5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(api_table)
    story.append(Spacer(1, 14))

    # Summary Rules
    story.append(Paragraph("4. Summary Development & Interaction Rules", h1_style))
    story.append(Paragraph("1. <b>Disable [Generate Questions]</b> whenever an unanswered AI question remains in the chat feed.", bullet_style))
    story.append(Paragraph("2. <b>Disable [Next Phase →]</b> until <code>ready_to_advance === true</code> is returned by the <code>/phase-check</code> endpoint.", bullet_style))
    story.append(Paragraph("3. <b>Enforce Dual Story Prerequisites:</b> Block story generation unless checklist is 100% complete AND Gatekeeper audit passed.", bullet_style))
    story.append(Paragraph("4. <b>Causeway Toast System:</b> Intercept HTTP error details and display via top-right Causeway toast notifications with full trace modal expander.", bullet_style))
    story.append(Paragraph("5. <b>Parallel Workspace Hydration:</b> On project load, execute <code>GET Project Details</code>, <code>GET RAG Docs</code>, and <code>GET Chat History</code> in parallel via <code>Promise.allSettled()</code>.", bullet_style))

    doc.build(story)
    print(f"Successfully generated PDF: {output_path}")

if __name__ == "__main__":
    build_ui_spec_pdf()
