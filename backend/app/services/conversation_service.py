import uuid
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session as DbSession

from app.models.orm import Conversation
from app.schemas.requests import ConversationCreate


class ConversationService:
    def __init__(self, db: DbSession):
        self.db = db

    def add_message(
        self, project_id: uuid.UUID, data: ConversationCreate
    ) -> Conversation:
        entry = Conversation(project_id=project_id, **data.model_dump())
        self.db.add(entry)
        self.db.commit()
        self.db.refresh(entry)
        return entry

    def get_history(
        self, project_id: uuid.UUID, limit: int = 500
    ) -> list[Conversation]:
        result = self.db.execute(
            select(Conversation)
            .where(Conversation.project_id == project_id)
            .order_by(Conversation.created_at.asc())
            .limit(limit)
        )
        return list(result.scalars().all())

    def get_pending_questions(
        self, project_id: uuid.UUID
    ) -> list[Conversation]:
        """Return AI question rows where answer IS NULL."""
        result = self.db.execute(
            select(Conversation)
            .where(
                Conversation.project_id == project_id,
                Conversation.role == "ai",
                Conversation.answer.is_(None),
            )
            .order_by(Conversation.created_at.asc())
        )
        return list(result.scalars().all())

    def _validate_active_round(
        self, entry: Conversation, current_phase: str | None
    ) -> str | None:
        entry_phase = entry.phase or "ingestion"
        if current_phase and entry_phase != current_phase:
            return f"Cannot modify item from previous phase '{entry_phase}'"
        return None

    def submit_answer(
        self, conversation_id: int, content: str, current_phase: str | None = None
    ) -> tuple[Conversation | None, str | None]:
        """Set the answer on the question row."""
        stmt = select(Conversation).where(Conversation.id == conversation_id)
        entry = self.db.execute(stmt).scalar_one_or_none()
        if not entry:
            return None, "Question not found"
        err = self._validate_active_round(entry, current_phase)
        if err:
            return None, err
        entry.answer = content
        entry.answered_at = datetime.now(timezone.utc)
        self.db.commit()
        self.db.refresh(entry)
        return entry, None

    def delete_message(
        self, conversation_id: int, current_phase: str | None = None
    ) -> tuple[bool, str | None]:
        stmt = select(Conversation).where(Conversation.id == conversation_id)
        entry = self.db.execute(stmt).scalar_one_or_none()
        if not entry:
            return False, "Conversation message not found"
        err = self._validate_active_round(entry, current_phase)
        if err:
            return False, err
        self.db.delete(entry)
        self.db.commit()
        return True, None

    def update_message(
        self, conversation_id: int, content: str, current_phase: str | None = None
    ) -> tuple[Conversation | None, str | None]:
        stmt = select(Conversation).where(Conversation.id == conversation_id)
        entry = self.db.execute(stmt).scalar_one_or_none()
        if not entry:
            return None, "Conversation message not found"
        err = self._validate_active_round(entry, current_phase)
        if err:
            return None, err
        entry.content = content
        self.db.commit()
        self.db.refresh(entry)
        return entry, None
