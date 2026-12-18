import uuid
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session as DbSession

from app.models.orm import Project
from app.schemas.requests import ProjectCreate, ProjectUpdate
from app.services.rag_service import RagService


class ProjectService:
    def __init__(self, db: DbSession, rag_service: RagService | None = None):
        self.db = db
        self._rag_service = rag_service

    @property
    def rag_service(self) -> RagService:
        if self._rag_service is None:
            self._rag_service = RagService()
        return self._rag_service

    def create(self, client_id: uuid.UUID, data: ProjectCreate) -> Project:
        project = Project(client_id=client_id, **data.model_dump())
        self.db.add(project)
        self.db.commit()
        self.db.refresh(project)
        return project

    def get(self, project_id: uuid.UUID) -> Project | None:
        return self.db.get(Project, project_id)

    def list(
        self, client_id: uuid.UUID, limit: int = 50, offset: int = 0
    ) -> list[Project]:
        result = self.db.execute(
            select(Project)
            .where(Project.client_id == client_id)
            .order_by(Project.created_at.desc())
            .offset(offset)
            .limit(limit)
        )
        return list(result.scalars().all())

    def update(self, project_id: uuid.UUID, data: ProjectUpdate) -> Project | None:
        project = self.get(project_id)
        if not project:
            return None
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(project, key, value)
        project.updated_at = datetime.now(timezone.utc)
        self.db.commit()
        self.db.refresh(project)
        return project

    def delete(self, project_id: uuid.UUID) -> bool:
        project = self.get(project_id)
        if not project:
            return False
        try:
            self.rag_service.delete_project_documents(str(project_id))
        except Exception:
            pass
        self.db.delete(project)
        self.db.commit()
        return True
