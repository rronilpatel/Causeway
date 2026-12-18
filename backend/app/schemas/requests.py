import uuid
from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# ── Client ─────────────────────────────────────────────
class ClientCreate(BaseModel):
    name: str
    output_style_template: str = "markdown"


class ClientUpdate(BaseModel):
    name: Optional[str] = None
    output_style_template: Optional[str] = None


class ClientResponse(BaseModel):
    client_id: uuid.UUID
    name: str
    output_style_template: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


# ── Project ───────────────────────────────────────────
class ProjectCreate(BaseModel):
    name: str
    title: Optional[str] = None
    problem_statement: Optional[str] = None
    project_brief: Optional[str] = None


class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    title: Optional[str] = None
    problem_statement: Optional[str] = None
    project_brief: Optional[str] = None
    status: Optional[str] = None
    phase: Optional[str] = None


class ProjectResponse(BaseModel):
    project_id: uuid.UUID
    client_id: uuid.UUID
    name: str
    title: str | None
    problem_statement: str | None = None
    project_brief: str | None = None
    user_stories: str | None = None
    gatekeeper_audit: str | None = None
    gatekeeper_passed: bool = False
    status: str
    phase: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class PhaseItem(BaseModel):
    key: str
    label: str
    step: int
    description: str


class PhasesListResponse(BaseModel):
    phases: list[PhaseItem]


# ── Conversation ──────────────────────────────────────
class ConversationCreate(BaseModel):
    role: str  # 'ai' or 'user'
    content: str
    phase: Optional[str] = None


class ConversationResponse(BaseModel):
    id: int
    project_id: uuid.UUID
    role: str
    content: str
    phase: str | None
    answer: Optional[str] = None
    answered_at: Optional[datetime] = None
    created_at: datetime

    model_config = {"from_attributes": True}


class AnswerSubmitRequest(BaseModel):
    content: str  # the user's answer text


# ── Checklist ──────────────────────────────────────────
class ChecklistItemResponse(BaseModel):
    id: uuid.UUID
    project_id: uuid.UUID
    category: str
    title: str
    description: str
    completed: bool
    status: str
    notes: str = ""
    verified_by: Optional[str] = None
    source_doc: Optional[str] = None
    is_indented: bool = False
    sort_order: int = 0
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class ChecklistUpdatePayload(BaseModel):
    completed: Optional[bool] = None
    status: Optional[str] = None
    notes: Optional[str] = None
    verified_by: Optional[str] = None
    source_doc: Optional[str] = None


class ChecklistSummaryResponse(BaseModel):
    project_id: uuid.UUID
    total_count: int
    completed_count: int
    percentage: int
    is_complete: bool


# ── RAG ────────────────────────────────────────────────
class DocumentUploadResponse(BaseModel):
    status: str
    document_id: str
    filename: str
    doc_type: str
    chunk_count: int


class ProjectDocumentItem(BaseModel):
    document_id: str
    filename: str
    doc_type: str
    total_chunks: int


class ProjectDocumentsResponse(BaseModel):
    project_id: uuid.UUID
    documents: list[ProjectDocumentItem]


class QueryRequest(BaseModel):
    question: str
    top_k: int = 5


class SourceChunk(BaseModel):
    content: str
    metadata: dict
    distance: float


class QueryResponse(BaseModel):
    answer: str
    sources: list[SourceChunk]


# ── AI ─────────────────────────────────────────────────
class CompleteRequest(BaseModel):
    prompt: str
    system_message: str | None = None


class CompleteResponse(BaseModel):
    response: str
    model: str
    ready_to_advance: bool = False
    questions: Optional[list[str]] = None


class PhaseCheckResponse(BaseModel):
    response: str
    model: str
    ready_to_advance: bool = False


class GenerateQuestionsRequest(BaseModel):
    user_prompt: Optional[str] = None
    system_message_override: Optional[str] = None


class WorkflowPromptOverrideRequest(BaseModel):
    user_prompt: Optional[str] = None
    system_message_override: Optional[str] = None


class EmbedRequest(BaseModel):
    text: str


class EmbedResponse(BaseModel):
    embedding: list[float]
    model: str


class StoriesResponse(BaseModel):
    user_stories: Optional[str] = None
    generated: bool = False
    items: Optional[list["UserStoryItemResponse"]] = None


class UserStoryItemResponse(BaseModel):
    id: uuid.UUID
    project_id: uuid.UUID
    story_number: str
    title: str
    user_role: Optional[str] = None
    feature_goal: Optional[str] = None
    business_value: Optional[str] = None
    acceptance_criteria: Optional[str] = None
    raw_content: Optional[str] = None
    status: str = "draft"
    sort_order: int = 0
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class UserStoryUpdatePayload(BaseModel):
    story_number: Optional[str] = None
    title: Optional[str] = None
    user_role: Optional[str] = None
    feature_goal: Optional[str] = None
    business_value: Optional[str] = None
    acceptance_criteria: Optional[str] = None
    status: Optional[str] = None


class GatekeeperAuditResponse(BaseModel):
    gatekeeper_audit: Optional[str] = None
    gatekeeper_passed: bool = False
    generated: bool = False

