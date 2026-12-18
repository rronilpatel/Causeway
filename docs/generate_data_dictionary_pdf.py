import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable,
    KeepTogether,
    PageBreak,
)


def build_data_dictionary_pdf(output_path="docs/causeway_database_data_dictionary.pdf"):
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

    header_tag_style = ParagraphStyle(
        "HeaderTag",
        fontName="Helvetica-Bold",
        fontSize=8,
        leading=10,
        textColor=colors.HexColor("#E31937"),
        spaceAfter=3,
    )

    title_style = ParagraphStyle(
        "DocTitle",
        fontName="Helvetica-Bold",
        fontSize=18,
        leading=22,
        textColor=colors.HexColor("#0F172A"),
        spaceAfter=8,
    )

    h1_style = ParagraphStyle(
        "Heading1_Custom",
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=15,
        textColor=colors.HexColor("#0F172A"),
        spaceBefore=10,
        spaceAfter=6,
    )

    h2_style = ParagraphStyle(
        "Heading2_Custom",
        fontName="Helvetica-Bold",
        fontSize=10,
        leading=13,
        textColor=colors.HexColor("#E31937"),
        spaceBefore=8,
        spaceAfter=4,
    )

    body_style = ParagraphStyle(
        "BodyText_Custom",
        fontName="Helvetica",
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor("#334155"),
        spaceAfter=4,
    )

    tbl_header_style = ParagraphStyle(
        "TblHeader",
        fontName="Helvetica-Bold",
        fontSize=8,
        leading=10,
        textColor=colors.white,
    )

    tbl_cell_style = ParagraphStyle(
        "TblCell",
        fontName="Helvetica",
        fontSize=7.5,
        leading=9.5,
        textColor=colors.HexColor("#1E293B"),
    )

    tbl_cell_bold = ParagraphStyle(
        "TblCellBold",
        fontName="Helvetica-Bold",
        fontSize=7.5,
        leading=9.5,
        textColor=colors.HexColor("#0F172A"),
    )

    # ── Top Header Bar ─────────────────────────────────────────────
    story.append(Paragraph("CAUSEWAY REQUIREMENTS GATHERING PLATFORM", header_tag_style))
    story.append(Paragraph("Database Data Dictionary & Entity-Relationship Model", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#E31937"), spaceAfter=8))

    meta_data = [
        [
            Paragraph("<b>Target Database:</b> PostgreSQL 15 & ChromaDB Vector Store", tbl_cell_style),
            Paragraph("<b>Environment:</b> Kubernetes (k3s) Production Cluster", tbl_cell_style),
        ],
        [
            Paragraph("<b>Schema Version:</b> 1.5 (Persistent BSA Checklist & ERD Model)", tbl_cell_style),
            Paragraph("<b>Document Status:</b> Approved System Architecture Spec", tbl_cell_style),
        ],
    ]
    meta_table = Table(meta_data, colWidths=[270, 270])
    meta_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#E2E8F0")),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("PADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    story.append(meta_table)
    story.append(Spacer(1, 10))

    # ── 1. Entity-Relationship Diagram (ERD) ──────────────────────
    story.append(Paragraph("1. Entity-Relationship Diagram (ERD)", h1_style))
    story.append(
        Paragraph(
            "The visual representation below outlines Causeway's complete database architecture, linking top-level enterprise clients to active projects, Q&A discovery nodes, persistent BSA quality governance checklists, and ChromaDB vector chunk embeddings. Primary keys are marked as <b>[PK]</b> and Foreign keys as <b>[FK]</b>.",
            body_style,
        )
    )

    erd_box_style = TableStyle(
        [
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#0F172A")),
            ("TEXTCOLOR", (0, 0), (-1, -1), colors.white),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("PADDING", (0, 0), (-1, -1), 6),
            ("BOX", (0, 0), (-1, -1), 1, colors.HexColor("#334155")),
        ]
    )

    erd_content = [
        [
            Paragraph("<font color='#FFFFFF'><b>CLIENTS</b><br/>[PK] client_id (UUID)<br/>name (VARCHAR)<br/>output_style_template (VARCHAR)<br/>created_at (TIMESTAMPTZ)</font>", tbl_cell_style),
            Paragraph("<font color='#FFFFFF'><b>PROJECTS</b><br/>[PK] project_id (UUID)<br/>[FK] client_id (UUID)<br/>name / title / phase / status<br/>problem_statement / project_brief<br/>user_stories (TEXT)</font>", tbl_cell_style),
        ],
        [
            Paragraph("<font color='#FFFFFF'><b>CONVERSATIONS</b><br/>[PK] id (INTEGER)<br/>[FK] project_id (UUID)<br/>role ('ai') / content (TEXT)<br/>phase (VARCHAR)<br/>answer (TEXT) / answered_at</font>", tbl_cell_style),
            Paragraph("<font color='#FFFFFF'><b>PROJECT_CHECKLIST_ITEMS</b><br/>[PK] id (UUID)<br/>[FK] project_id (UUID)<br/>category / title / description<br/>completed (BOOL) / status / notes<br/>verified_by / source_doc</font>", tbl_cell_style),
        ],
        [
            Paragraph("<font color='#FFFFFF'><b>CHECKLIST_TEMPLATES</b><br/>[PK] id (INTEGER)<br/>category / title / description<br/>sort_order (INT) / is_indented</font>", tbl_cell_style),
            Paragraph("<font color='#FFFFFF'><b>CHROMADB: causeway_rag</b><br/>[PK] document_id (STRING)<br/>[FK] project_id (METADATA)<br/>embedding VECTOR(384)<br/>document_text (TEXT)</font>", tbl_cell_style),
        ]
    ]

    erd_table = Table(erd_content, colWidths=[265, 265])
    erd_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#0F172A")),
                ("BACKGROUND", (1, 0), (1, 0), colors.HexColor("#1E1B4B")),
                ("BACKGROUND", (0, 1), (0, 1), colors.HexColor("#022C22")),
                ("BACKGROUND", (1, 1), (1, 1), colors.HexColor("#311313")),
                ("BACKGROUND", (0, 2), (0, 2), colors.HexColor("#1E293B")),
                ("BACKGROUND", (1, 2), (1, 2), colors.HexColor("#172554")),
                ("TEXTCOLOR", (0, 0), (-1, -1), colors.white),
                ("BOX", (0, 0), (-1, -1), 1, colors.HexColor("#475569")),
                ("INNERGRID", (0, 0), (-1, -1), 1, colors.HexColor("#334155")),
                ("PADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    story.append(erd_table)
    story.append(Spacer(1, 10))

    # ── 2. Architectural Principles & Conventions ─────────────────
    story.append(Paragraph("2. Architectural Principles & Data Conventions", h1_style))
    principles = [
        "<b>Primary Key Strategy:</b> UUID v4 identifiers (gen_random_uuid()) are used for top-level domain entities (clients, projects, project checklist items) to prevent enumeration attacks and support clean distributed record creation. Auto-increment integers are used for master templates and sequential Q&A conversation nodes.",
        "<b>Referential Integrity & Cascading Deletes:</b> Child tables enforce strict foreign key constraints with ON DELETE CASCADE referencing parent primary keys (e.g. deleting a project automatically purges all conversations, vector embeddings, and project checklist items).",
        "<b>Single-Row Q&A Threading Model:</b> In conversations, user answers are stored directly inline in the question row via answer and answered_at columns to guarantee linear atomicity without multi-row joining overhead.",
        "<b>Dual Story Prerequisites:</b> Generating User Stories (Phase 6) requires both 100% completion of project_checklist_items AND a passing Gatekeeper Audit (Phase 5).",
    ]
    for p in principles:
        story.append(Paragraph(f"• {p}", body_style))

    story.append(PageBreak())

    # ── 3. Detailed Data Dictionary ──────────────────────────────
    story.append(Paragraph("3. Detailed Data Dictionary", h1_style))

    def make_table(headers, rows, col_widths):
        data = [[Paragraph(h, tbl_header_style) for h in headers]]
        for r in rows:
            formatted_row = []
            for idx, cell in enumerate(r):
                style = tbl_cell_bold if idx == 0 else tbl_cell_style
                formatted_row.append(Paragraph(str(cell), style))
            data.append(formatted_row)
        t = Table(data, colWidths=col_widths)
        t.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
                    ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                    ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#E2E8F0")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("PADDING", (0, 0), (-1, -1), 3.5),
                ]
            )
        )
        return t

    # 3.1 clients
    story.append(Paragraph("3.1 Table: clients", h2_style))
    story.append(Paragraph("Stores top-level enterprise client profiles that own requirements workspaces.", body_style))
    clients_rows = [
        ["client_id", "uuid", "NO", "gen_random_uuid()", "PRIMARY KEY", "Globally unique primary key identifier."],
        ["name", "varchar(255)", "NO", "None", "None", "Full enterprise or client organization name."],
        ["output_style_template", "varchar(50)", "YES", "'markdown'", "ENUM REF", "Formatting template key for generated output."],
        ["created_at", "timestamptz", "YES", "now()", "None", "UTC timestamp when client profile was created."],
        ["updated_at", "timestamptz", "YES", "now()", "None", "UTC timestamp when client profile was last updated."],
    ]
    story.append(make_table(["Column", "Data Type", "Null?", "Default", "Key / Constraint", "Description"], clients_rows, [70, 65, 30, 75, 80, 220]))
    story.append(Spacer(1, 8))

    # 3.2 projects
    story.append(Paragraph("3.2 Table: projects", h2_style))
    story.append(Paragraph("Represents an active requirements-gathering workspace executing the 6-phase discovery lifecycle.", body_style))
    projects_rows = [
        ["project_id", "uuid", "NO", "gen_random_uuid()", "PRIMARY KEY", "Globally unique workspace identifier."],
        ["client_id", "uuid", "NO", "None", "FOREIGN KEY", "References clients(client_id) ON DELETE CASCADE."],
        ["name", "varchar(255)", "NO", "None", "None", "Short descriptive title of project workspace."],
        ["title", "varchar(500)", "YES", "NULL", "None", "Full formal project title or charter name."],
        ["status", "varchar(50)", "YES", "'active'", "ENUM REF", "Workspace status ('active', 'completed', 'archived')."],
        ["phase", "varchar(50)", "YES", "'ingestion'", "ENUM REF", "Active workflow phase ('ingestion' .. 'stories')."],
        ["problem_statement", "text", "YES", "NULL", "None", "High-level summary of business problem addressed."],
        ["project_brief", "text", "YES", "NULL", "None", "Background context, scope parameters, and notes."],
        ["user_stories", "text", "YES", "NULL", "None", "Final compiled Markdown user stories generated in Phase 6."],
        ["gatekeeper_audit", "text", "YES", "NULL", "None", "Persisted Markdown report from Gatekeeper 4-Pillar Quality Audit."],
        ["gatekeeper_passed", "boolean", "YES", "false", "None", "Boolean indicator showing if Gatekeeper 4-Pillar Audit passed."],
        ["created_at", "timestamptz", "YES", "now()", "None", "UTC timestamp when workspace was created."],
        ["updated_at", "timestamptz", "YES", "now()", "None", "UTC timestamp when workspace was updated."],
    ]
    story.append(make_table(["Column", "Data Type", "Null?", "Default", "Key / Constraint", "Description"], projects_rows, [75, 65, 30, 75, 80, 215]))
    story.append(Spacer(1, 8))

    # 3.3 conversations
    story.append(Paragraph("3.3 Table: conversations", h2_style))
    story.append(Paragraph("Stores single-row Q&A discovery nodes containing AI questions and inline user answers.", body_style))
    conversations_rows = [
        ["id", "integer", "NO", "nextval(seq)", "PRIMARY KEY", "Auto-incrementing unique question node ID."],
        ["project_id", "uuid", "NO", "None", "FOREIGN KEY", "References projects(project_id) ON DELETE CASCADE."],
        ["role", "varchar(20)", "NO", "'ai'", "ENUM REF", "Origin role ('ai' for question nodes)."],
        ["content", "text", "NO", "None", "None", "Verbatim text of AI-generated discovery question."],
        ["phase", "varchar(50)", "YES", "NULL", "ENUM REF", "Workflow phase during which question was asked."],
        ["answer", "text", "YES", "NULL", "None", "Inline user response text (NULL = unanswered)."],
        ["answered_at", "timestamptz", "YES", "NULL", "None", "UTC timestamp when answer was submitted/edited."],
        ["created_at", "timestamptz", "YES", "now()", "None", "UTC timestamp when question was generated."],
    ]
    story.append(make_table(["Column", "Data Type", "Null?", "Default", "Key / Constraint", "Description"], conversations_rows, [65, 65, 30, 75, 80, 225]))

    story.append(PageBreak())

    # 3.4 checklist_templates
    story.append(Paragraph("3.4 Table: checklist_templates", h2_style))
    story.append(Paragraph("Master template table storing default BSA Quality Governance checklist categories, titles, and enhanced descriptions.", body_style))
    templates_rows = [
        ["id", "integer", "NO", "nextval(seq)", "PRIMARY KEY", "Auto-incrementing master template ID."],
        ["category", "varchar(255)", "NO", "None", "None", "Category header (e.g. 🎯 Scope & Objectives)."],
        ["title", "varchar(255)", "NO", "None", "None", "Short checklist item title."],
        ["description", "text", "NO", "None", "None", "Enhanced professional BA verification description."],
        ["sort_order", "integer", "YES", "0", "None", "Display sorting priority for template rendering."],
        ["is_indented", "boolean", "YES", "false", "None", "Flag indicating if item is a sub-item."],
    ]
    story.append(make_table(["Column", "Data Type", "Null?", "Default", "Key / Constraint", "Description"], templates_rows, [70, 65, 30, 75, 80, 220]))
    story.append(Spacer(1, 8))

    # 3.5 project_checklist_items
    story.append(Paragraph("3.5 Table: project_checklist_items", h2_style))
    story.append(Paragraph("Per-project persistent checklist instances tracking verification completion, status, and editable project notes.", body_style))
    proj_chk_rows = [
        ["id", "uuid", "NO", "gen_random_uuid()", "PRIMARY KEY", "Unique project checklist item identifier."],
        ["project_id", "uuid", "NO", "None", "FOREIGN KEY", "References projects(project_id) ON DELETE CASCADE."],
        ["category", "varchar(255)", "NO", "None", "None", "Category title for organization."],
        ["title", "varchar(255)", "NO", "None", "None", "Checklist item title."],
        ["description", "text", "NO", "None", "None", "Detailed BA verification guidelines."],
        ["completed", "boolean", "YES", "false", "None", "Boolean completion status (True = verified)."],
        ["status", "varchar(50)", "YES", "'Pending'", "ENUM REF", "Status string ('Pending', 'In Progress', 'Completed')."],
        ["notes", "text", "YES", "''", "None", "Editable per-project notes added by BA."],
        ["verified_by", "varchar(255)", "YES", "NULL", "None", "Name/role of analyst verifying item."],
        ["source_doc", "varchar(255)", "YES", "NULL", "None", "Reference document filename for verification."],
        ["is_indented", "boolean", "YES", "false", "None", "Flag indicating sub-item status."],
        ["sort_order", "integer", "YES", "0", "None", "Display ordering priority."],
        ["created_at", "timestamptz", "YES", "now()", "None", "UTC timestamp when item was created."],
        ["updated_at", "timestamptz", "YES", "now()", "None", "UTC timestamp when item was updated."],
    ]
    story.append(make_table(["Column", "Data Type", "Null?", "Default", "Key / Constraint", "Description"], proj_chk_rows, [75, 65, 30, 75, 80, 215]))
    story.append(Spacer(1, 8))

    # 3.6 user_stories
    story.append(Paragraph("3.6 Table: user_stories", h2_style))
    story.append(Paragraph("Normalized table storing individual compiled user story rows with Gherkin acceptance criteria.", body_style))
    user_stories_rows = [
        ["id", "uuid", "NO", "gen_random_uuid()", "PRIMARY KEY", "Unique user story record identifier."],
        ["project_id", "uuid", "NO", "None", "FOREIGN KEY", "References projects(project_id) ON DELETE CASCADE."],
        ["story_number", "varchar(50)", "NO", "None", "INDEX", "Story identifier code (e.g. 'US-001')."],
        ["title", "varchar(255)", "NO", "None", "None", "Short descriptive title of user story feature."],
        ["user_role", "varchar(255)", "YES", "NULL", "None", "Target user persona (e.g. 'Business Analyst')."],
        ["feature_goal", "text", "YES", "NULL", "None", "Core action requirement ('I want to...')."],
        ["business_value", "text", "YES", "NULL", "None", "Target outcome justification ('So that...')."],
        ["acceptance_criteria", "text", "YES", "NULL", "None", "Formatted Given/When/Then Gherkin scenarios."],
        ["raw_content", "text", "YES", "NULL", "None", "Complete Markdown content string for story."],
        ["status", "varchar(50)", "YES", "'draft'", "ENUM REF", "Workflow review status ('draft', 'approved')."],
        ["sort_order", "integer", "YES", "0", "None", "Ordering priority index for display."],
        ["created_at", "timestamptz", "YES", "now()", "None", "UTC timestamp when story was created."],
        ["updated_at", "timestamptz", "YES", "now()", "None", "UTC timestamp when story was updated."],
    ]
    story.append(make_table(["Column", "Data Type", "Null?", "Default", "Key / Constraint", "Description"], user_stories_rows, [75, 65, 30, 75, 80, 215]))
    story.append(Spacer(1, 8))

    # 3.7 ChromaDB causeway_rag
    story.append(Paragraph("3.7 Vector Store Collection: ChromaDB (causeway_rag)", h2_style))
    story.append(Paragraph("Unstructured vector database collection holding chunked document context for RAG assembly.", body_style))
    rag_rows = [
        ["document_id", "string", "NO", "uuid-hex", "PRIMARY KEY", "Chunk identifier format: {project_id}-{hash}-chunk-{n}."],
        ["project_id", "string", "NO", "None", "METADATA INDEX", "Indexed metadata property for strict project filtering."],
        ["embedding", "vector(384)", "NO", "None", "VECTOR INDEX", "384-dimensional dense float vector (all-MiniLM-L6-v2)."],
        ["document_text", "string", "NO", "None", "DOCUMENT", "Parsed text content of document chunk."],
        ["filename", "string", "NO", "None", "METADATA", "Original uploaded source filename (PDF, DOCX, TXT, etc.)."],
        ["doc_type", "string", "NO", "None", "ENUM REF", "Document classification (transcripts, docs, sheets)."],
    ]
    story.append(make_table(["Column", "Data Type", "Null?", "Default", "Key / Constraint", "Description"], rag_rows, [75, 65, 30, 75, 80, 215]))

    # Build PDF
    doc.build(story)
    print(f"Successfully generated {output_path}")


if __name__ == "__main__":
    build_data_dictionary_pdf()
