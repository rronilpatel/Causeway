import json
import re
import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session as DbSession

from app.database import get_db
from app.models import UserStory
from app.schemas.requests import (
    CompleteResponse,
    ConversationCreate,
    GatekeeperAuditResponse,
    PhaseCheckResponse,
    PhaseItem,
    PhasesListResponse,
    ProjectCreate,
    ProjectResponse,
    ProjectUpdate,
    StoriesResponse,
    UserStoryItemResponse,
    UserStoryUpdatePayload,
    WorkflowPromptOverrideRequest,
)
from app.services.project_service import ProjectService
from app.services.context_assembly import ContextAssemblyService
from app.services.ai_service import AiService
from app.services.conversation_service import ConversationService
from app.services.checklist_service import ChecklistService

router = APIRouter(prefix="/clients/{client_id}/projects", tags=["projects"])
phases_router = APIRouter(prefix="/projects", tags=["projects"])

WORKFLOW_PHASES = [
    {"key": "ingestion", "label": "Ingestion", "step": 1, "description": "Document upload phase"},
    {"key": "boundaries", "label": "Boundaries", "step": 2, "description": "Scope, actors, and constraints"},
    {"key": "business_rules", "label": "Business Rules", "step": 3, "description": "Logic, workflows, decision points"},
    {"key": "data_details", "label": "Data Details", "step": 4, "description": "Entities, fields, validation"},
    {"key": "gatekeeper", "label": "Gatekeeper", "step": 5, "description": "4-pillar completeness audit"},
    {"key": "stories", "label": "User Stories", "step": 6, "description": "User story compilation"},
]


@phases_router.get("/phases", response_model=PhasesListResponse)
def list_phases():
    return PhasesListResponse(phases=[PhaseItem(**p) for p in WORKFLOW_PHASES])


def get_project_service(db: DbSession = Depends(get_db)) -> ProjectService:
    return ProjectService(db)


@router.post("/", response_model=ProjectResponse, status_code=201)
def create_project(
    client_id: uuid.UUID,
    data: ProjectCreate,
    svc: ProjectService = Depends(get_project_service),
):
    return svc.create(client_id, data)


@router.get("/", response_model=list[ProjectResponse])
def list_projects(
    client_id: uuid.UUID,
    limit: int = 50,
    offset: int = 0,
    svc: ProjectService = Depends(get_project_service),
):
    return svc.list(client_id, limit=limit, offset=offset)


@router.get("/{project_id}", response_model=ProjectResponse)
def get_project(
    client_id: uuid.UUID,
    project_id: uuid.UUID,
    svc: ProjectService = Depends(get_project_service),
):
    project = svc.get(project_id)
    if not project or project.client_id != client_id:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@router.put("/{project_id}", response_model=ProjectResponse)
def update_project(
    client_id: uuid.UUID,
    project_id: uuid.UUID,
    data: ProjectUpdate,
    svc: ProjectService = Depends(get_project_service),
):
    project = svc.update(project_id, data)
    if not project or project.client_id != client_id:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@router.delete("/{project_id}", status_code=204)
def delete_project(
    client_id: uuid.UUID,
    project_id: uuid.UUID,
    svc: ProjectService = Depends(get_project_service),
):
    project = svc.get(project_id)
    if not project or project.client_id != client_id:
        raise HTTPException(status_code=404, detail="Project not found")
    svc.delete(project_id)


import json
import re


def _format_json_to_markdown_summary(data: dict) -> str:
    """Format any structured JSON response dictionary into a full, clean Markdown summary report."""
    parts = []

    # 1. Validation Status & Quality Assessment
    val_status = data.get("validation_status", data.get("status", ""))
    if val_status:
        parts.append(f"### 🛡️ Gatekeeper Validation Status: `{val_status}`\n")

    val_sum = data.get("validation_summary", {})
    if isinstance(val_sum, dict):
        assess = val_sum.get("overall_quality_assessment", "")
        findings = val_sum.get("key_findings", "")
        if assess:
            parts.append(f"**Overall Quality Assessment:** {assess}\n")
        if findings:
            parts.append(f"**Key Findings:** {findings}\n")

    gate = data.get("overall_quality_gate", {})
    if isinstance(gate, dict) and gate:
        score = gate.get("score", "")
        rec = gate.get("recommendation", "")
        if score or rec:
            parts.append(f"**Quality Audit Score:** `{score}` | **Recommendation:** {rec}\n")

    summary_text = data.get("quality_gatekeeper_summary", data.get("summary", data.get("response", data.get("evaluation", ""))))
    if isinstance(summary_text, str) and summary_text.strip():
        parts.append(f"**Summary:** {summary_text}\n")

    # 2. Pillar Analysis / Validation Breakdown
    pillars = data.get("pillar_analysis", data.get("pillar_validation", {}))
    if isinstance(pillars, dict) and pillars:
        parts.append("#### 🏛️ Requirements Pillar Audit Breakdown\n")
        for pillar_name, p_info in pillars.items():
            if isinstance(p_info, dict):
                comp = p_info.get("completeness", p_info.get("status", "COMPLETE"))
                assess = p_info.get("assessment", "")
                gaps = p_info.get("gaps_or_recommendations", p_info.get("details", ""))
                parts.append(f"- **{pillar_name.upper()}** (`{comp}`):")
                if assess:
                    parts.append(f"  • *Assessment:* {assess}")
                if gaps and gaps != "N/A":
                    if isinstance(gaps, list):
                        for g in gaps:
                            parts.append(f"  • {g}")
                    else:
                        parts.append(f"  • *Gaps / Recommendations:* {gaps}")
                parts.append("")
            elif isinstance(p_info, str):
                parts.append(f"- **{pillar_name.upper()}**: {p_info}\n")

    # 3. Actionable Recommendations
    recs = data.get("quality_gatekeeper_recommendations", data.get("recommendations", {}))
    if isinstance(recs, dict):
        actions = recs.get("actionable_feedback", recs.get("actions", []))
        if isinstance(actions, list) and actions:
            parts.append("#### 💡 Actionable Quality Recommendations\n")
            for idx, act in enumerate(actions, 1):
                parts.append(f"{idx}. {act}")

    # 4. Handle remaining keys that were not captured above
    known_keys = {
        "validation_status", "status", "validation_summary", "overall_quality_gate",
        "quality_gatekeeper_summary", "summary", "response", "evaluation",
        "pillar_analysis", "pillar_validation", "quality_gatekeeper_recommendations", "recommendations"
    }
    other_parts = []
    for k, v in data.items():
        if k.lower() not in known_keys:
            title = k.replace("_", " ").title()
            if isinstance(v, str):
                other_parts.append(f"**{title}:** {v}")
            elif isinstance(v, (dict, list)):
                other_parts.append(f"**{title}:**\n" + json.dumps(v, indent=2))
            else:
                other_parts.append(f"**{title}:** {v}")

    if other_parts:
        parts.append("#### 📋 Additional Details\n" + "\n\n".join(other_parts))

    if parts:
        return "\n".join(parts)

    return json.dumps(data, indent=2)


def _parse_completion_json(resp_text: str) -> tuple[bool, str]:
    if not resp_text:
        return False, "No evaluation generated."

    def _extract_result(data: dict) -> tuple[bool, str]:
        norm_data = {str(k).lower().replace(" ", "_"): v for k, v in data.items()}
        summary = _format_json_to_markdown_summary(data)

        # 1. Explicit boolean "complete" or "ready_to_advance"
        if "complete" in norm_data:
            return bool(norm_data["complete"]), summary
        if "ready_to_advance" in norm_data:
            return bool(norm_data["ready_to_advance"]), summary

        # 2. Check "validation_status" or "status" string (e.g. PASS, PASS_WITH_CONDITIONS, COMPLETE)
        val_status = str(norm_data.get("validation_status", norm_data.get("status", ""))).upper()
        if val_status:
            is_failed = any(bad in val_status for bad in ["INCOMPLETE", "FAILED", "REJECTED", "PARTIALLY"])
            is_passed = any(good in val_status for good in ["PASS", "COMPLETE", "APPROVED", "SATISFIED", "HIGH"])
            if is_passed and not is_failed:
                return True, summary
            if is_failed:
                return False, summary

        # 3. Check "overall_quality_gate" recommendation / score
        if "overall_quality_gate" in norm_data and isinstance(norm_data["overall_quality_gate"], dict):
            rec = str(norm_data["overall_quality_gate"].get("recommendation", "")).lower()
            is_pass = any(good in rec for good in ["pass", "complete", "approved"]) and not any(bad in rec for bad in ["incomplete", "fail", "reject"])
            return is_pass, summary

        return False, summary

    # Attempt 1: Direct JSON parsing
    try:
        data = json.loads(resp_text)
        if isinstance(data, dict):
            return _extract_result(data)
    except Exception:
        pass

    # Attempt 2: Truncated JSON repair (appending missing quotes and braces)
    for suffix in ['"', '"\n}', '"}\n}', '\n}', '"}']:
        try:
            data = json.loads(resp_text.strip() + suffix)
            if isinstance(data, dict):
                return _extract_result(data)
        except Exception:
            continue

    # Attempt 3: Regex fallback if JSON string was cut off mid-stream
    import re
    complete_match = re.search(r'"complete"\s*:\s*(true|false)', resp_text, re.IGNORECASE)
    summary_match = re.search(r'"summary"\s*:\s*"([\s\S]*)', resp_text, re.IGNORECASE)
    if complete_match:
        is_complete = complete_match.group(1).lower() == "true"
        raw_summary = summary_match.group(1).strip() if summary_match else resp_text
        # Clean up unclosed trailing quotes if truncated
        clean_summary = raw_summary.rstrip('"\n} ')
        return is_complete, clean_summary

    return False, f"Invalid JSON response:\n\n{resp_text}"


def _is_ready_to_advance(text: str) -> bool:
    is_ready, _ = _parse_completion_json(text)
    return is_ready


@router.post("/{project_id}/generate-questions", response_model=CompleteResponse)
async def generate_questions(
    client_id: uuid.UUID,
    project_id: uuid.UUID,
    body: WorkflowPromptOverrideRequest = WorkflowPromptOverrideRequest(),
    db: DbSession = Depends(get_db),
):
    svc = ProjectService(db)
    project = svc.get(project_id)
    if not project or project.client_id != client_id:
        raise HTTPException(status_code=404, detail="Project not found")

    ctx_svc = ContextAssemblyService(db)
    context = ctx_svc.build_phase_context(
        project,
        user_prompt=body.user_prompt,
        system_message_override=body.system_message_override,
    )

    ai_svc = AiService()
    result = await ai_svc.complete(
        prompt=context["user_prompt"],
        system_message=context["system_message"],
    )
    resp_text = result["response"]

    # Parse individual questions from JSON or numbered list
    parsed_questions = []
    try:
        data = json.loads(resp_text)
        if isinstance(data, dict) and "questions" in data and isinstance(data["questions"], list):
            parsed_questions = [str(q).strip() for q in data["questions"] if str(q).strip()]
    except Exception:
        pass

    if not parsed_questions:
        matches = re.findall(r'^\s*(?:\d+[\.\)]|\-|\*)\s*(.+)$', resp_text, re.MULTILINE)
        parsed_questions = [m.strip() for m in matches if len(m.strip()) > 10]

    # Save each question as an individual, distinct Conversation node in DB
    conv_svc = ConversationService(db)
    if parsed_questions:
        for q_text in parsed_questions:
            conv_svc.add_message(
                project_id,
                ConversationCreate(role="ai", content=q_text, phase=project.phase),
            )
    else:
        conv_svc.add_message(
            project_id,
            ConversationCreate(role="ai", content=resp_text, phase=project.phase),
        )

    is_ready, _ = _parse_completion_json(resp_text)
    return CompleteResponse(
        response=resp_text,
        model=result["model"],
        ready_to_advance=is_ready,
        questions=parsed_questions if parsed_questions else None,
    )


@router.post("/{project_id}/phase-check", response_model=PhaseCheckResponse)
async def phase_check(
    client_id: uuid.UUID,
    project_id: uuid.UUID,
    body: WorkflowPromptOverrideRequest = WorkflowPromptOverrideRequest(),
    db: DbSession = Depends(get_db),
):
    svc = ProjectService(db)
    project = svc.get(project_id)
    if not project or project.client_id != client_id:
        raise HTTPException(status_code=404, detail="Project not found")

    conv_svc = ConversationService(db)
    history = conv_svc.get_history(project.project_id)
    unanswered = [m for m in history if m.role == 'ai' and m.phase == project.phase and not m.answer]
    if unanswered:
        return PhaseCheckResponse(
            response=f"⚠️ INCOMPLETE: There are {len(unanswered)} unanswered discovery question(s) in phase '{project.phase}'. All questions in the phase must be answered before evaluating phase readiness.",
            model="system-validator",
            ready_to_advance=False,
        )

    ctx_svc = ContextAssemblyService(db)
    context = ctx_svc.build_phase_check_context(
        project,
        user_prompt=body.user_prompt,
        system_message_override=body.system_message_override,
    )

    ai_svc = AiService()
    result = await ai_svc.complete(
        prompt=context["user_prompt"],
        system_message=context["system_message"],
        response_format={
            "type": "object",
            "properties": {
                "complete": {"type": "boolean"},
                "summary": {"type": "string"}
            },
            "required": ["complete", "summary"]
        },
        max_tokens=1500,
    )
    resp_text = result["response"]
    is_ready, summary_text = _parse_completion_json(resp_text)

    return PhaseCheckResponse(
        response=summary_text,
        model=result["model"],
        ready_to_advance=is_ready,
    )


@router.post("/{project_id}/gatekeeper", response_model=PhaseCheckResponse)
async def gatekeeper(
    client_id: uuid.UUID,
    project_id: uuid.UUID,
    body: WorkflowPromptOverrideRequest = WorkflowPromptOverrideRequest(),
    db: DbSession = Depends(get_db),
):
    svc = ProjectService(db)
    project = svc.get(project_id)
    if not project or project.client_id != client_id:
        raise HTTPException(status_code=404, detail="Project not found")

    ctx_svc = ContextAssemblyService(db)
    context = ctx_svc.build_gatekeeper_context(
        project,
        user_prompt=body.user_prompt,
        system_message_override=body.system_message_override,
    )

    ai_svc = AiService()
    result = await ai_svc.complete(
        prompt=context["user_prompt"],
        system_message=context["system_message"],
        response_format={
            "type": "object",
            "properties": {
                "ready_to_advance": {"type": "boolean"},
                "summary": {"type": "string"}
            },
            "required": ["ready_to_advance", "summary"]
        },
        max_tokens=2000,
    )
    resp_text = result["response"]
    is_ready, summary_text = _parse_completion_json(resp_text)

    # Persist Gatekeeper Audit report & pass status to Project record in DB
    project.gatekeeper_audit = summary_text
    project.gatekeeper_passed = is_ready
    db.commit()

    return PhaseCheckResponse(
        response=summary_text,
        model=result["model"],
        ready_to_advance=is_ready,
    )


@router.get("/{project_id}/gatekeeper", response_model=GatekeeperAuditResponse)
def get_saved_gatekeeper_audit(
    client_id: uuid.UUID,
    project_id: uuid.UUID,
    db: DbSession = Depends(get_db),
):
    svc = ProjectService(db)
    project = svc.get(project_id)
    if not project or project.client_id != client_id:
        raise HTTPException(status_code=404, detail="Project not found")

    return GatekeeperAuditResponse(
        gatekeeper_audit=project.gatekeeper_audit,
        gatekeeper_passed=bool(project.gatekeeper_passed),
        generated=bool(project.gatekeeper_audit and project.gatekeeper_audit.strip()),
    )


@router.delete("/{project_id}/gatekeeper")
def delete_gatekeeper_audit(
    client_id: uuid.UUID,
    project_id: uuid.UUID,
    db: DbSession = Depends(get_db),
):
    svc = ProjectService(db)
    project = svc.get(project_id)
    if not project or project.client_id != client_id:
        raise HTTPException(status_code=404, detail="Project not found")

    project.gatekeeper_audit = None
    project.gatekeeper_passed = False
    db.commit()
    return {"detail": "Gatekeeper audit cleared successfully"}


def _parse_user_stories_into_models(project_id: uuid.UUID, text: str) -> list[UserStory]:
    """Parse JSON or Markdown output of generated user stories into individual UserStory ORM models."""
    if not text or not text.strip():
        return []

    # 1. Try parsing direct JSON output from LLM first!
    clean_text = text.strip()
    if clean_text.startswith("```json"):
        clean_text = clean_text[7:]
    if clean_text.startswith("```"):
        clean_text = clean_text[3:]
    if clean_text.endswith("```"):
        clean_text = clean_text[:-3]
    clean_text = clean_text.strip()

    try:
        data = None
        for suffix in ["", "}]}", "}]}]}", "]}", "\n}", '"\n}\n]}']:
            try:
                data = json.loads(clean_text + suffix)
                break
            except Exception:
                continue

        if data is not None:
            if isinstance(data, dict) and "stories" in data:
                data = data["stories"]
            elif isinstance(data, dict) and "user_stories" in data:
                data = data["user_stories"]

            if isinstance(data, list):
                json_models = []
                for idx, item in enumerate(data, 1):
                    if isinstance(item, dict):
                        story_num = item.get("story_number") or item.get("id") or f"US-{idx:03d}"
                        if not str(story_num).startswith("US-"):
                            story_num = f"US-{idx:03d}"

                        title = item.get("title") or item.get("name") or f"User Story {idx}"
                        role = item.get("user_role") or item.get("role") or item.get("persona")
                        goal = item.get("feature_goal") or item.get("goal") or item.get("want")
                        value = item.get("business_value") or item.get("value") or item.get("so_that")
                        ac = item.get("acceptance_criteria") or item.get("criteria") or item.get("gherkin")

                        if isinstance(ac, list):
                            ac = "\n".join([f"* {step}" if not str(step).startswith('*') else str(step) for step in ac])

                        json_models.append(
                            UserStory(
                                project_id=project_id,
                                story_number=str(story_num),
                                title=str(title)[:255],
                                user_role=str(role) if role else None,
                                feature_goal=str(goal) if goal else None,
                                business_value=str(value) if value else None,
                                acceptance_criteria=str(ac) if ac else None,
                                raw_content=json.dumps(item, indent=2),
                                status="draft",
                                sort_order=idx,
                            )
                        )
                if json_models:
                    return json_models
    except Exception:
        pass

    # 2. Markdown Splitter Fallback
    pattern = r'\n(?=(?:###?\s*|####\s*|\*\*)?(?:User\s+Story|US|Story)\s*(?:-\d+|\s+\d+(?:\.\d+)?|\d+)?|\nUser\s+Story\s+\d+(?:\.\d+)?:)'
    story_blocks = re.split(pattern, text, flags=re.IGNORECASE)
    
    if len(story_blocks) <= 1:
        story_blocks = re.split(r'\n(?=User\s+Story\s+\d+(?:\.\d+)?|\bUS-\d+)', text, flags=re.IGNORECASE)

    models = []
    sort_idx = 1
    for block in story_blocks:
        b = block.strip()
        if not b or len(b) < 15:
            continue

        # Skip introductory/preamble text blocks that are not actual user stories
        if "As a " not in b and "As an " not in b and "Acceptance Criteria" not in b and "Given " not in b and "I want" not in b:
            continue

        # Generate strictly unique sequential story number (US-001, US-002, US-003...)
        story_num = f"US-{sort_idx:03d}"

        # Clean title from first line
        lines = [l.strip() for l in b.split('\n') if l.strip() and not l.strip().startswith('---')]
        if not lines:
            continue

        title_clean = re.sub(r'^[#*\s]+', '', lines[0])
        title_clean = re.sub(r'^(?:User Story|US|Story)\s*(?:-\d+|\s+\d+(?:\.\d+)?|\d+)?[:\s-]*', '', title_clean, flags=re.IGNORECASE).strip()
        
        if (not title_clean or len(title_clean) < 3 or title_clean.lower().startswith('feature') or title_clean.lower().startswith('epic')) and len(lines) > 1:
            # If line 0 was a feature/epic header, use line 1 for story title
            title_clean = re.sub(r'^[#*\s]+', '', lines[1])
            title_clean = re.sub(r'^(?:User Story|US|Story)\s*(?:-\d+|\s+\d+(?:\.\d+)?|\d+)?[:\s-]*', '', title_clean, flags=re.IGNORECASE).strip()

        if not title_clean or len(title_clean) < 3:
            title_clean = f"User Story {sort_idx}"

        role = None
        match_role = re.search(r'\bAs\s+a[n]?\s+(.*?),(?=\s+I\s+want|\s+I\s+need)', b, re.IGNORECASE)
        if match_role:
            role = match_role.group(1).strip()

        goal = None
        match_goal = re.search(r'\bI\s+(?:want|need)\s+to\s+(.*?)(?=\s+so\s+that|\n|$)', b, re.IGNORECASE)
        if match_goal:
            goal = match_goal.group(1).strip()

        value = None
        match_val = re.search(r'\bso\s+that\s+(.*?)(?=\n\n|\n#|\n\*\*Acceptance|\nAcceptance|$)', b, re.IGNORECASE | re.DOTALL)
        if match_val:
            value = match_val.group(1).strip().split('\n')[0]

        ac = None
        match_ac = re.search(r'(?:###?\s*Acceptance Criteria|\*\*Acceptance Criteria\*\*:?|Acceptance Criteria:?)(.*)', b, re.IGNORECASE | re.DOTALL)
        if match_ac:
            ac = match_ac.group(1).strip()

        models.append(
            UserStory(
                project_id=project_id,
                story_number=story_num,
                title=title_clean[:255],
                user_role=role,
                feature_goal=goal,
                business_value=value,
                acceptance_criteria=ac if ac else b,
                raw_content=b,
                status="draft",
                sort_order=sort_idx,
            )
        )
        sort_idx += 1

    return models


@router.post("/{project_id}/stories", response_model=CompleteResponse)
async def generate_stories(
    client_id: uuid.UUID,
    project_id: uuid.UUID,
    body: WorkflowPromptOverrideRequest = WorkflowPromptOverrideRequest(),
    db: DbSession = Depends(get_db),
):
    svc = ProjectService(db)
    project = svc.get(project_id)
    if not project or project.client_id != client_id:
        raise HTTPException(status_code=404, detail="Project not found")

    # 1. Prerequisite Check: Checklist must be 100% complete
    checklist_svc = ChecklistService(db)
    checklist_summary = checklist_svc.get_checklist_summary(project_id)
    if not checklist_summary.is_complete:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot generate user stories: BSA Quality Checklist is not complete ({checklist_summary.completed_count}/{checklist_summary.total_count} items verified). All checklist items must be completed prior to story compilation.",
        )

    # 2. Prerequisite Check: Gatekeeper Audit must pass
    if not project.gatekeeper_passed:
        gk_summary = project.gatekeeper_audit or "No Gatekeeper Audit record found. Please execute the Phase 5 Gatekeeper Audit first."
        raise HTTPException(
            status_code=400,
            detail=f"Cannot generate user stories: Gatekeeper Audit has not passed.\n\nGatekeeper Audit Findings:\n{gk_summary}",
        )

    # Build stories context & generate stories
    ctx_svc = ContextAssemblyService(db)
    context = ctx_svc.build_stories_context(
        project,
        user_prompt=body.user_prompt,
        system_message_override=body.system_message_override,
    )

    ai_svc = AiService()
    result = await ai_svc.complete(
        prompt=context["user_prompt"],
        system_message=context["system_message"],
        response_format={
            "type": "object",
            "properties": {
                "user_stories": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "story_number": {"type": "string"},
                            "title": {"type": "string"},
                            "user_role": {"type": "string"},
                            "feature_goal": {"type": "string"},
                            "business_value": {"type": "string"},
                            "acceptance_criteria": {"type": "string"}
                        },
                        "required": ["story_number", "title", "user_role", "feature_goal", "business_value", "acceptance_criteria"]
                    }
                }
            },
            "required": ["user_stories"]
        },
        max_tokens=8000,
    )
    resp_text = result["response"]

    # Persist generated stories to project record
    project.user_stories = resp_text

    # Clear existing individual user stories for this project and insert parsed rows
    db.query(UserStory).filter(UserStory.project_id == project_id).delete()
    parsed_items = _parse_user_stories_into_models(project_id, resp_text)
    for item in parsed_items:
        db.add(item)

    db.commit()

    return CompleteResponse(
        response=resp_text,
        model=result["model"],
        ready_to_advance=True,  # Stories is terminal phase
    )


@router.get("/{project_id}/stories", response_model=StoriesResponse)
def get_stories(
    client_id: uuid.UUID,
    project_id: uuid.UUID,
    db: DbSession = Depends(get_db),
):
    svc = ProjectService(db)
    project = svc.get(project_id)
    if not project or project.client_id != client_id:
        raise HTTPException(status_code=404, detail="Project not found")

    story_items = db.query(UserStory).filter(UserStory.project_id == project_id).order_by(UserStory.sort_order).all()

    # Auto-migrate legacy user_stories text blob into individual UserStory rows if missing
    if not story_items and project.user_stories and project.user_stories.strip():
        parsed_items = _parse_user_stories_into_models(project_id, project.user_stories)
        for item in parsed_items:
            db.add(item)
        db.commit()
        story_items = db.query(UserStory).filter(UserStory.project_id == project_id).order_by(UserStory.sort_order).all()

    return StoriesResponse(
        user_stories=project.user_stories,
        generated=bool(project.user_stories and project.user_stories.strip()),
        items=story_items,
    )


@router.put("/{project_id}/stories/{story_id}", response_model=UserStoryItemResponse)
def update_user_story(
    client_id: uuid.UUID,
    project_id: uuid.UUID,
    story_id: uuid.UUID,
    payload: UserStoryUpdatePayload,
    db: DbSession = Depends(get_db),
):
    svc = ProjectService(db)
    project = svc.get(project_id)
    if not project or project.client_id != client_id:
        raise HTTPException(status_code=404, detail="Project not found")

    story = db.query(UserStory).filter(UserStory.id == story_id, UserStory.project_id == project_id).first()
    if not story:
        raise HTTPException(status_code=404, detail="User story not found")

    if payload.story_number is not None:
        story.story_number = payload.story_number
    if payload.title is not None:
        story.title = payload.title
    if payload.user_role is not None:
        story.user_role = payload.user_role
    if payload.feature_goal is not None:
        story.feature_goal = payload.feature_goal
    if payload.business_value is not None:
        story.business_value = payload.business_value
    if payload.acceptance_criteria is not None:
        story.acceptance_criteria = payload.acceptance_criteria
    if payload.status is not None:
        story.status = payload.status

    db.commit()
    db.refresh(story)
    return story


@router.delete("/{project_id}/stories/{story_id}")
def delete_user_story(
    client_id: uuid.UUID,
    project_id: uuid.UUID,
    story_id: uuid.UUID,
    db: DbSession = Depends(get_db),
):
    svc = ProjectService(db)
    project = svc.get(project_id)
    if not project or project.client_id != client_id:
        raise HTTPException(status_code=404, detail="Project not found")

    story = db.query(UserStory).filter(UserStory.id == story_id, UserStory.project_id == project_id).first()
    if not story:
        raise HTTPException(status_code=404, detail="User story not found")

    db.delete(story)
    db.commit()
    return {"detail": "User story deleted successfully"}


@router.delete("/{project_id}/stories")
def delete_stories(
    client_id: uuid.UUID,
    project_id: uuid.UUID,
    db: DbSession = Depends(get_db),
):
    svc = ProjectService(db)
    project = svc.get(project_id)
    if not project or project.client_id != client_id:
        raise HTTPException(status_code=404, detail="Project not found")

    project.user_stories = None
    db.query(UserStory).filter(UserStory.project_id == project_id).delete()
    db.commit()
    return {"detail": "User stories cleared successfully"}


@router.put("/{project_id}/advance", response_model=ProjectResponse)
def advance_phase(
    client_id: uuid.UUID,
    project_id: uuid.UUID,
    db: DbSession = Depends(get_db),
):
    phase_keys = [p["key"] for p in WORKFLOW_PHASES]

    svc = ProjectService(db)
    project = svc.get(project_id)
    if not project or project.client_id != client_id:
        raise HTTPException(status_code=404, detail="Project not found")

    current_idx = phase_keys.index(project.phase) if project.phase in phase_keys else -1
    if current_idx >= len(phase_keys) - 1:
        raise HTTPException(status_code=400, detail="Already at final phase")

    next_phase = phase_keys[current_idx + 1]
    from app.schemas.requests import ProjectUpdate
    updated = svc.update(project_id, ProjectUpdate(phase=next_phase))
    return updated
