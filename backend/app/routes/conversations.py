import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session as DbSession

from pydantic import BaseModel

from app.database import get_db
from app.models.orm import Project
from app.schemas.requests import AnswerSubmitRequest, ConversationCreate, ConversationResponse
from app.services.conversation_service import ConversationService
from app.services.project_service import ProjectService

router = APIRouter(prefix="/projects/{project_id}/conversations", tags=["conversations"])
testing_router = APIRouter(prefix="/projects/{project_id}/conversations", tags=["testing"])


def get_conversation_service(db: DbSession = Depends(get_db)) -> ConversationService:
    return ConversationService(db)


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


@router.post("/", response_model=ConversationResponse, status_code=201)
def add_message(
    project_id: uuid.UUID,
    data: ConversationCreate,
    _project: Project = Depends(_verify_project),
    svc: ConversationService = Depends(get_conversation_service),
):
    return svc.add_message(project_id, data)


@router.get("/", response_model=list[ConversationResponse])
def get_history(
    project_id: uuid.UUID,
    limit: int = 500,
    _project: Project = Depends(_verify_project),
    svc: ConversationService = Depends(get_conversation_service),
):
    return svc.get_history(project_id, limit=limit)


@testing_router.get("/pending", response_model=list[ConversationResponse])
def get_pending_questions(
    project_id: uuid.UUID,
    _project: Project = Depends(_verify_project),
    svc: ConversationService = Depends(get_conversation_service),
):
    return svc.get_pending_questions(project_id)


class ConversationUpdate(BaseModel):
    content: str


@router.put("/{conversation_id}/answer", response_model=ConversationResponse)
def submit_answer(
    project_id: uuid.UUID,
    conversation_id: int,
    data: AnswerSubmitRequest,
    project: Project = Depends(_verify_project),
    svc: ConversationService = Depends(get_conversation_service),
):
    """Submit or update the answer for a specific question node in the current phase."""
    updated, error = svc.submit_answer(conversation_id, data.content, current_phase=project.phase)
    if error:
        status_code = 404 if "not found" in error.lower() else 400
        raise HTTPException(status_code=status_code, detail=error)
    return updated


@router.delete("/{conversation_id}", status_code=204)
def delete_message(
    project_id: uuid.UUID,
    conversation_id: int,
    project: Project = Depends(_verify_project),
    svc: ConversationService = Depends(get_conversation_service),
):
    success, error = svc.delete_message(conversation_id, current_phase=project.phase)
    if not success:
        status_code = 404 if "not found" in error.lower() else 400
        raise HTTPException(status_code=status_code, detail=error)


@router.put("/{conversation_id}", response_model=ConversationResponse)
def update_message(
    project_id: uuid.UUID,
    conversation_id: int,
    data: ConversationUpdate,
    project: Project = Depends(_verify_project),
    svc: ConversationService = Depends(get_conversation_service),
):
    updated, error = svc.update_message(conversation_id, data.content, current_phase=project.phase)
    if error:
        status_code = 404 if "not found" in error.lower() else 400
        raise HTTPException(status_code=status_code, detail=error)
    return updated
