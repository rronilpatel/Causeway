import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session as DbSession

from app.database import get_db
from app.models.orm import Project
from app.schemas.requests import (
    ChecklistItemResponse,
    ChecklistSummaryResponse,
    ChecklistUpdatePayload,
)
from app.services.checklist_service import ChecklistService
from app.services.project_service import ProjectService

router = APIRouter(prefix="/projects/{project_id}/checklist", tags=["checklist"])


def get_checklist_service(db: DbSession = Depends(get_db)) -> ChecklistService:
    return ChecklistService(db)


def get_project_service(db: DbSession = Depends(get_db)) -> ProjectService:
    return ProjectService(db)


def _verify_project(
    project_id: uuid.UUID,
    svc: ProjectService = Depends(get_project_service),
) -> Project:
    project = svc.get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@router.get("/", response_model=list[ChecklistItemResponse])
def get_project_checklist(
    project_id: uuid.UUID,
    _project: Project = Depends(_verify_project),
    svc: ChecklistService = Depends(get_checklist_service),
):
    """Retrieve the project's persistent checklist items, auto-populating if first access."""
    return svc.get_or_create_project_checklist(project_id)


@router.get("/summary", response_model=ChecklistSummaryResponse)
def get_checklist_summary(
    project_id: uuid.UUID,
    _project: Project = Depends(_verify_project),
    svc: ChecklistService = Depends(get_checklist_service),
):
    """Retrieve completion count and percentage summary for the project checklist."""
    return svc.get_checklist_summary(project_id)


@router.patch("/{item_id}", response_model=ChecklistItemResponse)
def update_checklist_item(
    project_id: uuid.UUID,
    item_id: uuid.UUID,
    data: ChecklistUpdatePayload,
    _project: Project = Depends(_verify_project),
    svc: ChecklistService = Depends(get_checklist_service),
):
    """Update completion state, status, or editable notes for a project checklist item."""
    updated, error = svc.update_item(project_id, item_id, data)
    if error:
        raise HTTPException(status_code=404, detail=error)
    return updated
