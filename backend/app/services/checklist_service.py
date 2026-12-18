import uuid
from datetime import datetime, timezone
from sqlalchemy import select, func
from sqlalchemy.orm import Session as DbSession

from app.models.orm import ChecklistTemplate, ProjectChecklistItem, Project
from app.schemas.requests import ChecklistUpdatePayload, ChecklistSummaryResponse
from app.services.checklist_seed import DEFAULT_CHECKLIST_TEMPLATES


class ChecklistService:
    def __init__(self, db: DbSession):
        self.db = db

    def ensure_templates_seeded(self) -> None:
        """Seed master checklist_templates if empty."""
        stmt = select(func.count(ChecklistTemplate.id))
        count = self.db.execute(stmt).scalar() or 0
        if count == 0:
            for item in DEFAULT_CHECKLIST_TEMPLATES:
                template = ChecklistTemplate(**item)
                self.db.add(template)
            self.db.commit()

    def get_or_create_project_checklist(
        self, project_id: uuid.UUID
    ) -> list[ProjectChecklistItem]:
        """Return all checklist items for a project, auto-populating from master templates if missing."""
        self.ensure_templates_seeded()

        stmt = (
            select(ProjectChecklistItem)
            .where(ProjectChecklistItem.project_id == project_id)
            .order_by(ProjectChecklistItem.sort_order.asc(), ProjectChecklistItem.created_at.asc())
        )
        items = list(self.db.execute(stmt).scalars().all())

        if not items:
            # Seed project checklist from master templates
            templates_stmt = select(ChecklistTemplate).order_by(ChecklistTemplate.sort_order.asc())
            templates = list(self.db.execute(templates_stmt).scalars().all())

            for tmpl in templates:
                item = ProjectChecklistItem(
                    project_id=project_id,
                    category=tmpl.category,
                    title=tmpl.title,
                    description=tmpl.description,
                    completed=False,
                    status="Pending",
                    notes="",
                    is_indented=tmpl.is_indented,
                    sort_order=tmpl.sort_order,
                )
                self.db.add(item)
            self.db.commit()

            items = list(self.db.execute(stmt).scalars().all())

        return items

    def update_item(
        self, project_id: uuid.UUID, item_id: uuid.UUID, data: ChecklistUpdatePayload
    ) -> tuple[ProjectChecklistItem | None, str | None]:
        """Update completion status, status string, or notes for a project checklist item."""
        stmt = select(ProjectChecklistItem).where(
            ProjectChecklistItem.id == item_id,
            ProjectChecklistItem.project_id == project_id,
        )
        item = self.db.execute(stmt).scalar_one_or_none()
        if not item:
            return None, "Checklist item not found for this project"

        if data.completed is not None:
            item.completed = data.completed
            item.status = "Completed" if data.completed else "Pending"
        if data.status is not None:
            item.status = data.status
            if data.status == "Completed":
                item.completed = True
            elif data.status == "Pending":
                item.completed = False
        if data.notes is not None:
            item.notes = data.notes
        if data.verified_by is not None:
            item.verified_by = data.verified_by
        if data.source_doc is not None:
            item.source_doc = data.source_doc

        item.updated_at = datetime.now(timezone.utc)
        self.db.commit()
        self.db.refresh(item)
        return item, None

    def get_checklist_summary(self, project_id: uuid.UUID) -> ChecklistSummaryResponse:
        """Calculate checklist completion percentage and status."""
        items = self.get_or_create_project_checklist(project_id)
        total = len(items)
        completed = sum(1 for item in items if item.completed or item.status == "Completed")
        percentage = round((completed / total) * 100) if total > 0 else 0
        is_complete = completed == total and total > 0

        return ChecklistSummaryResponse(
            project_id=project_id,
            total_count=total,
            completed_count=completed,
            percentage=percentage,
            is_complete=is_complete,
        )
