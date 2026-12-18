import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def create_causeway_presentation(output_path="demo_project/causeway_team_presentation.pptx"):
    prs = Presentation()
    # Set slide dimensions to 16:9 widescreen
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Color Palette
    BG_DARK = RGBColor(9, 13, 22)        # #090D16
    CARD_BG = RGBColor(15, 23, 42)       # #0F172A
    CARD_BORDER = RGBColor(30, 41, 59)   # #1E293B
    TEXT_WHITE = RGBColor(248, 250, 252) # #F8FAFC
    TEXT_MUTED = RGBColor(148, 163, 184)# #94A3B8
    RED_ACCENT = RGBColor(227, 25, 55)   # #E31937
    PINK_ACCENT = RGBColor(255, 77, 109) # #FF4D6D
    EMERALD_ACCENT = RGBColor(16, 185, 129) # #10B981

    logo_path = "frontend/public/cgi-causeway-logo-icon.png"

    def apply_background(slide, color=BG_DARK):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = color

    def add_header(slide, title_text, category_text="CAUSEWAY PLATFORM DEMO"):
        # Header text box
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(9.5), Inches(1.0))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p_cat = tf.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = RED_ACCENT
        p_cat.font.name = "Arial"

        p_title = tf.add_paragraph()
        p_title.text = title_text
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_WHITE
        p_title.font.name = "Arial"

        # Add Logo on top right if file exists
        if os.path.exists(logo_path):
            slide.shapes.add_picture(logo_path, Inches(10.8), Inches(0.4), width=Inches(1.8))

    blank_layout = prs.slide_layouts[6]

    # ── SLIDE 1: Title Slide ──────────────────────────────────
    slide1 = prs.slides.add_slide(blank_layout)
    apply_background(slide1, BG_DARK)

    # Title Card Accent Line
    line = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(2.2), Inches(0.15), Inches(3.2))
    line.fill.solid()
    line.fill.fore_color.rgb = RED_ACCENT
    line.line.color.rgb = RED_ACCENT

    tb1 = slide1.shapes.add_textbox(Inches(1.2), Inches(2.1), Inches(10.5), Inches(3.5))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p0 = tf1.paragraphs[0]
    p0.text = "CAUSEWAY REQUIREMENTS INTELLIGENCE ENGINE"
    p0.font.size = Pt(12)
    p0.font.bold = True
    p0.font.color.rgb = RED_ACCENT

    p1 = tf1.add_paragraph()
    p1.text = "Automated Discovery, Quality Governance & User Story Compilation"
    p1.font.size = Pt(28)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_WHITE
    p1.space_before = Pt(8)

    p2 = tf1.add_paragraph()
    p2.text = "Project Walkthrough: CloudScale Ops (Global Tech Solutions)"
    p2.font.size = Pt(16)
    p2.font.color.rgb = TEXT_MUTED
    p2.space_before = Pt(12)

    if os.path.exists(logo_path):
        slide1.shapes.add_picture(logo_path, Inches(1.2), Inches(5.6), width=Inches(2.4))

    # ── SLIDE 2: The Business & Technical Problem ─────────────
    slide2 = prs.slides.add_slide(blank_layout)
    apply_background(slide2)
    add_header(slide2, "The Problem: Multi-Cloud Requirements & Operational Churn")

    # 3 Cards Layout
    cards_data = [
        ("Fragmented Deployment Scripts", "200+ microservices across AWS EKS, Azure AKS, and on-premise clusters managed via disjointed shell scripts, creating 45-minute deployment downtime windows."),
        ("Security & Compliance Failures", "Frequent SOC2 audit failures caused by missing immutable audit logging, unencrypted inter-service traffic, and credentials hardcoded in Git manifests."),
        ("Unmonitored Cloud Spending", "Lack of multi-cluster cost allocation and telemetry visualization resulting in unmonitored infrastructure spending exceeding $1.2M annually."),
    ]

    for idx, (ctitle, cdesc) in enumerate(cards_data):
        left_pos = Inches(0.8 + idx * 3.9)
        card = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, Inches(1.8), Inches(3.7), Inches(4.8))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = CARD_BORDER

        tb = slide2.shapes.add_textbox(left_pos + Inches(0.2), Inches(2.0), Inches(3.3), Inches(4.4))
        tf = tb.text_frame
        tf.word_wrap = True

        p_t = tf.paragraphs[0]
        p_t.text = ctitle
        p_t.font.size = Pt(15)
        p_t.font.bold = True
        p_t.font.color.rgb = PINK_ACCENT

        p_d = tf.add_paragraph()
        p_d.text = cdesc
        p_d.font.size = Pt(11)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(10)

    # ── SLIDE 3: The Solution - 6-Phase Gated Workflow ────────
    slide3 = prs.slides.add_slide(blank_layout)
    apply_background(slide3)
    add_header(slide3, "The Solution: 6-Phase Gated AI Discovery Workflow")

    phases = [
        ("1. Ingestion", "Upload BRDs, specs, & Teams transcripts into RAG storage."),
        ("2. Boundaries", "Discover scope, actors, roles, and external system boundaries."),
        ("3. Business Rules", "Define progressive canary deployment stages & rollback logic."),
        ("4. Data Details", "Specify Prometheus metrics, Vault tokens, and field constraints."),
        ("5. Gatekeeper", "Audit completeness across 4 Core Requirement Pillars."),
        ("6. Stories", "Compile Gherkin User Stories with Given/When/Then acceptance criteria."),
    ]

    for idx, (pname, pdesc) in enumerate(phases):
        row = idx // 3
        col = idx % 3
        left = Inches(0.8 + col * 3.9)
        top = Inches(1.8 + row * 2.5)

        card = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, Inches(3.7), Inches(2.2))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = CARD_BORDER

        tb = slide3.shapes.add_textbox(left + Inches(0.2), top + Inches(0.15), Inches(3.3), Inches(1.9))
        tf = tb.text_frame
        tf.word_wrap = True

        p_t = tf.paragraphs[0]
        p_t.text = pname
        p_t.font.size = Pt(14)
        p_t.font.bold = True
        p_t.font.color.rgb = TEXT_WHITE

        p_d = tf.add_paragraph()
        p_d.text = pdesc
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(6)

    # ── SLIDE 4: BSA Quality Governance Checklist Matrix ──────
    slide4 = prs.slides.add_slide(blank_layout)
    apply_background(slide4)
    add_header(slide4, "BSA Quality Governance: 30 Master Verification Criteria")

    tb4 = slide4.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(11.7), Inches(5.2))
    tf4 = tb4.text_frame
    tf4.word_wrap = True

    categories = [
        ("🎯 Scope & Objectives", "Problem statements, solution briefs, in-scope vs out-of-scope boundaries."),
        ("👥 User & Persona Modeling", "Okta OIDC roles: DevOps, SRE Leads, SecOps Auditors, FinOps Analysts."),
        ("⚙️ Functional Requirements", "4-stage progressive canary rollouts, Istio service mesh network topology."),
        ("🔒 Security & Compliance", "Zero-Trust mTLS STRICT mode, HashiCorp Vault secrets, AWS S3 Object Lock 7-year retention."),
        ("📊 Data & Analytics", "Prometheus telemetry, Grafana dashboards, Kube-State-Metrics cost allocation."),
        ("⚡ Performance & SLA", "30-second automatic rollback latency, PagerDuty alert triggers, SLO thresholds."),
    ]

    for cat, desc in categories:
        p = tf4.add_paragraph() if tf4.paragraphs[0].text else tf4.paragraphs[0]
        p.text = f"• {cat}"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = PINK_ACCENT
        p.space_before = Pt(8)

        pd = tf4.add_paragraph()
        pd.text = f"  {desc}"
        pd.font.size = Pt(11)
        pd.font.color.rgb = TEXT_MUTED

    # ── SLIDE 5: Checklist-Aware Context Assembly & Prompt Injection ──
    slide5 = prs.slides.add_slide(blank_layout)
    apply_background(slide5)
    add_header(slide5, "Checklist-Aware Context Assembly & Prompt Injection")

    # Left box: How it works
    card_l = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    card_l.fill.solid()
    card_l.fill.fore_color.rgb = CARD_BG
    card_l.line.color.rgb = CARD_BORDER

    tb_l = slide5.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.4))
    tf_l = tb_l.text_frame
    tf_l.word_wrap = True
    p = tf_l.paragraphs[0]
    p.text = "Dynamic Category-to-Phase Mapping"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE

    items = [
        "Phase 2 (Boundaries) ──► Scope & Objectives, User Modeling",
        "Phase 3 (Business Rules) ──► Functional Requirements, Security",
        "Phase 4 (Data Details) ──► Data Analytics, Performance SLAs",
        "Phase 6 (Stories) ──► All 30 Verified Items + Custom Notes",
    ]
    for it in items:
        p = tf_l.add_paragraph()
        p.text = f"• {it}"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # Right box: Benefit
    card_r = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.8))
    card_r.fill.solid()
    card_r.fill.fore_color.rgb = CARD_BG
    card_r.line.color.rgb = CARD_BORDER

    tb_r = slide5.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.4))
    tf_r = tb_r.text_frame
    tf_r.word_wrap = True
    p = tf_r.paragraphs[0]
    p.text = "Targeted AI Question Generation"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = EMERALD_ACCENT

    b_items = [
        "Eliminates generic AI questions by pointing the LLM directly at pending quality gaps.",
        "Injects custom BA verification notes into prompt context.",
        "Guarantees requirements coverage prior to story compilation.",
        "Enforces Dual Story Prerequisites (100% Checklist + Gatekeeper Pass).",
    ]
    for bi in b_items:
        p = tf_r.add_paragraph()
        p.text = f"✓ {bi}"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # ── SLIDE 6: The 4 Gatekeeper Audit Pillars ──────────────
    slide6 = prs.slides.add_slide(blank_layout)
    apply_background(slide6)
    add_header(slide6, "Step 5: The 4 Core Gatekeeper Audit Pillars")

    pillars = [
        ("👤 1. Actors & Roles", "Validates Okta OIDC SSO bindings, RBAC permission limits, and user personas."),
        ("🎯 2. Functional Targets", "Evaluates progressive 4-stage canary deployment evaluation windows and rollback criteria."),
        ("💡 3. Business Value", "Confirms reduction in 45-min downtime windows and $1.2M cloud spending."),
        ("⚠️ 4. Constraints & Edge Cases", "Verifies mTLS STRICT mode, Vault secret injection, and S3 7-year audit retention."),
    ]

    for idx, (title, desc) in enumerate(pillars):
        row = idx // 2
        col = idx % 2
        left = Inches(0.8 + col * 5.8)
        top = Inches(1.8 + row * 2.5)

        card = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, Inches(5.5), Inches(2.2))
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = CARD_BORDER

        tb = slide6.shapes.add_textbox(left + Inches(0.2), top + Inches(0.2), Inches(5.1), Inches(1.8))
        tf = tb.text_frame
        tf.word_wrap = True

        p_t = tf.paragraphs[0]
        p_t.text = title
        p_t.font.size = Pt(15)
        p_t.font.bold = True
        p_t.font.color.rgb = PINK_ACCENT

        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(11)
        p_d.font.color.rgb = TEXT_MUTED
        p_d.space_before = Pt(6)

    # ── SLIDE 7: Agile Output & Enterprise Security ───────────
    slide7 = prs.slides.add_slide(blank_layout)
    apply_background(slide7)
    add_header(slide7, "Developer-Ready Agile Output & 100% Local Security")

    # Left: Story snippet
    card_l7 = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(6.5), Inches(4.8))
    card_l7.fill.solid()
    card_l7.fill.fore_color.rgb = CARD_BG
    card_l7.line.color.rgb = CARD_BORDER

    tb_l7 = slide7.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(6.1), Inches(4.4))
    tf_l7 = tb_l7.text_frame
    tf_l7.word_wrap = True
    p = tf_l7.paragraphs[0]
    p.text = "Gherkin Acceptance Criteria Output"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = EMERALD_ACCENT

    snippet = (
        "Feature: Progressive Canary Deployment Automation\n"
        "  As an SRE Lead\n"
        "  I want to configure progressive canary evaluation stages\n"
        "  So that failed deployments trigger automatic rollback.\n\n"
        "  Scenario: Automatic Rollback on Error Rate Spike\n"
        "    Given an active canary deployment at 25% traffic in AWS EKS\n"
        "    When Prometheus reports HTTP 5xx errors > 1.5% for 3 min\n"
        "    Then CloudScale Ops shall abort the canary rollout\n"
        "    And revert Istio VirtualService traffic to 100% stable pods."
    )
    p_code = tf_l7.add_paragraph()
    p_code.text = snippet
    p_code.font.size = Pt(9.5)
    p_code.font.name = "Courier"
    p_code.font.color.rgb = TEXT_MUTED
    p_code.space_before = Pt(8)

    # Right: Security points
    card_r7 = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.6), Inches(1.8), Inches(4.9), Inches(4.8))
    card_r7.fill.solid()
    card_r7.fill.fore_color.rgb = CARD_BG
    card_r7.line.color.rgb = CARD_BORDER

    tb_r7 = slide7.shapes.add_textbox(Inches(7.8), Inches(2.0), Inches(4.5), Inches(4.4))
    tf_r7 = tb_r7.text_frame
    tf_r7.word_wrap = True
    p = tf_r7.paragraphs[0]
    p.text = "Enterprise Data Privacy"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE

    sec_points = [
        "100% Local Inference via Ollama / Gemma 2B.",
        "Self-Hosted PostgreSQL & ChromaDB Vector RAG.",
        "Zero External Data Leakage to Third-Party APIs.",
        "Deployable via Docker Compose & Kubernetes.",
        "Instant Markdown & JSON Export for Jira / Azure DevOps.",
    ]
    for sp in sec_points:
        p = tf_r7.add_paragraph()
        p.text = f"🛡️ {sp}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    prs.save(output_path)
    print(f"Successfully created PowerPoint presentation: {output_path}")

if __name__ == "__main__":
    create_causeway_presentation()
