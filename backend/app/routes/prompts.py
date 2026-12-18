from fastapi import APIRouter, HTTPException

from app.prompts.templates import PROMPT_TEMPLATES, get_prompt_template

router = APIRouter(prefix="/prompts", tags=["testing"])


@router.get("/")
def list_prompts():
    """Retrieve all default prompt templates grouped by workflow phase."""
    return PROMPT_TEMPLATES


@router.get("/{phase}")
def get_phase_prompts(phase: str):
    """Retrieve prompt templates for a specific workflow phase."""
    phase_key = phase.lower()
    if phase_key not in PROMPT_TEMPLATES:
        raise HTTPException(
            status_code=404,
            detail=f"Prompt templates for phase '{phase}' not found. Available phases: {list(PROMPT_TEMPLATES.keys())}",
        )
    return get_prompt_template(phase_key)
