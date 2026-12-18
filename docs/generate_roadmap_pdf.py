import os
import sys
import re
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
)

def md_to_reportlab_tags(text):
    """Convert basic markdown bold, italic, inline code, and links to reportlab XML tags."""
    # Escape HTML special chars except tags we insert
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    # Bold **text**
    text = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", text)
    # Italic *text*
    text = re.sub(r"\*(.*?)\*", r"<i>\1</i>", text)
    # Code `text`
    text = re.sub(r"`(.*?)`", r'<font name="Courier" color="#1E293B">\1</font>', text)
    # Links [text](url) -> text
    text = re.sub(r"\[(.*?)\]\(.*?\)", r"<b>\1</b>", text)
    return text

def build_roadmap_pdf(
    md_path="docs/future-features-roadmap.md",
    output_path="docs/future-features-roadmap.pdf",
):
    if not os.path.exists(md_path):
        print(f"Error: {md_path} not found.")
        sys.exit(1)

    with open(md_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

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
        fontSize=20,
        leading=24,
        textColor=colors.HexColor("#0F172A"),
        alignment=0,
        spaceAfter=4,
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
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor("#E31937"),
        spaceBefore=8,
        spaceAfter=4,
    )

    body_style = ParagraphStyle(
        "Body_Custom",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9,
        leading=12.5,
        textColor=colors.HexColor("#334155"),
        spaceAfter=5,
    )

    bullet_style = ParagraphStyle(
        "Bullet_Custom",
        parent=body_style,
        leftIndent=12,
        spaceAfter=3,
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

    in_table = False
    table_lines = []

    def flush_table(lines_list):
        if not lines_list:
            return None
        parsed_rows = []
        for l in lines_list:
            cells = [c.strip() for c in l.strip().strip("|").split("|")]
            if all(set(c).issubset({"-", ":", " "}) for c in cells):
                continue  # skip separator line
            parsed_rows.append(cells)

        if not parsed_rows:
            return None

        # Build ReportLab Table
        table_data = []
        for row_idx, row in enumerate(parsed_rows):
            formatted_row = []
            for col in row:
                st = tbl_header_style if row_idx == 0 else tbl_cell_style
                formatted_row.append(Paragraph(md_to_reportlab_tags(col), st))
            table_data.append(formatted_row)

        col_widths = [135, 95, 75, 227]
        t = Table(table_data, colWidths=col_widths)
        t.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
                ("ALIGN", (0, 0), (-1, -1), "LEFT"),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
            ])
        )
        return t

    i = 0
    while i < len(lines):
        line = lines[i].rstrip("\n")

        # Table detection
        if line.startswith("|"):
            table_lines.append(line)
            i += 1
            continue
        elif table_lines:
            t_obj = flush_table(table_lines)
            if t_obj:
                story.append(Spacer(1, 4))
                story.append(t_obj)
                story.append(Spacer(1, 8))
            table_lines = []

        if not line.strip():
            i += 1
            continue

        if line.startswith("# "):
            text = md_to_reportlab_tags(line[2:].strip())
            story.append(Paragraph(text, title_style))
            story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#E31937"), spaceBefore=4, spaceAfter=8))
        elif line.startswith("## "):
            text = md_to_reportlab_tags(line[3:].strip())
            story.append(Spacer(1, 6))
            story.append(Paragraph(text, h1_style))
            story.append(HRFlowable(width="100%", thickness=0.75, color=colors.HexColor("#94A3B8"), spaceBefore=2, spaceAfter=6))
        elif line.startswith("### "):
            text = md_to_reportlab_tags(line[4:].strip())
            story.append(Paragraph(text, h2_style))
        elif line.startswith("---"):
            story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#E2E8F0"), spaceBefore=6, spaceAfter=6))
        elif line.startswith("* ") or line.startswith("- "):
            text = md_to_reportlab_tags(line[2:].strip())
            story.append(Paragraph(f"• {text}", bullet_style))
        elif line.startswith("  - ") or line.startswith("  * "):
            text = md_to_reportlab_tags(line[4:].strip())
            sub_bullet = ParagraphStyle("SubBullet", parent=bullet_style, leftIndent=22)
            story.append(Paragraph(f"– {text}", sub_bullet))
        else:
            text = md_to_reportlab_tags(line.strip())
            story.append(Paragraph(text, body_style))

        i += 1

    if table_lines:
        t_obj = flush_table(table_lines)
        if t_obj:
            story.append(t_obj)

    doc.build(story)
    print(f"PDF generated successfully at {output_path}")

if __name__ == "__main__":
    build_roadmap_pdf()
