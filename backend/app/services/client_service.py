import uuid
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session as DbSession

from app.models.orm import Client
from app.schemas.requests import ClientCreate, ClientUpdate
from app.services.rag_service import RagService


class ClientService:
    def __init__(self, db: DbSession, rag_service: RagService | None = None):
        self.db = db
        self._rag_service = rag_service

    @property
    def rag_service(self) -> RagService:
        if self._rag_service is None:
            self._rag_service = RagService()
        return self._rag_service

    def create(self, data: ClientCreate) -> Client:
        client = Client(**data.model_dump())
        self.db.add(client)
        self.db.commit()
        self.db.refresh(client)
        return client

    def get(self, client_id: uuid.UUID) -> Client | None:
        return self.db.get(Client, client_id)

    def list(self, limit: int = 50, offset: int = 0) -> list[Client]:
        result = self.db.execute(
            select(Client).order_by(Client.created_at.desc()).offset(offset).limit(limit)
        )
        return list(result.scalars().all())

    def update(self, client_id: uuid.UUID, data: ClientUpdate) -> Client | None:
        client = self.get(client_id)
        if not client:
            return None
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(client, key, value)
        client.updated_at = datetime.now(timezone.utc)
        self.db.commit()
        self.db.refresh(client)
        return client

    def delete(self, client_id: uuid.UUID) -> bool:
        client = self.get(client_id)
        if not client:
            return False
        for project in client.projects:
            try:
                self.rag_service.delete_project_documents(str(project.project_id))
            except Exception:
                pass
        self.db.delete(client)
        self.db.commit()
        return True
