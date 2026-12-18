import uuid
from typing import Optional
from sqlalchemy.orm import Session as DbSession

from app.models.orm import Project
from app.prompts.templates import get_prompt_template
from app.services.conversation_service import ConversationService
from app.services.checklist_service import ChecklistService
from app.services.rag_service import RagService

PHASE_CHECKLIST_CATEGORY_MAP = {
    "ingestion": [],
    "boundaries": [
        "🎯 Scope & Objectives",
        "👥 User & Persona Modeling",
    ],
    "business_rules": [
        "⚙️ Functional Requirements",
        "🔒 Security & Compliance",
    ],
    "data_details": [
        "📊 Data & Analytics",
        "⚡ Performance & SLA",
    ],
}


class ContextAssemblyService:
    def __init__(self, db: DbSession):
        self.db = db
        self.rag = RagService()
        self.conversation_svc = ConversationService(db)
        self.checklist_svc = ChecklistService(db)

    def _format_project_details(self, project: Project) -> str:
        details = [f"Project Name: {project.name}"]
        if project.title:
            details.append(f"Project Title: {project.title}")
        details.append(
            f"Problem Statement: {project.problem_statement if project.problem_statement else 'Not specified'}"
        )
        details.append(
            f"Project Brief: {project.project_brief if project.project_brief else 'Not specified'}"
        )
        return "\n".join(details)

    def _format_unverified_checklist(self, project_id: uuid.UUID, phase: str) -> str:
        categories = PHASE_CHECKLIST_CATEGORY_MAP.get(phase, [])
        if not categories:
            return ""

        items = self.checklist_svc.get_or_create_project_checklist(project_id)
        unverified = [
            item
            for item in items
            if not item.completed and item.status != "Completed" and item.category in categories
        ]

        if not unverified:
            return "All checklist items for this phase have been verified and marked Complete."

        formatted_lines = []
        for item in unverified:
            line = f"• [{item.category}] {item.title}: {item.description}"
            if item.notes:
                line += f" (Current Notes: {item.notes})"
            formatted_lines.append(line)
        return "\n".join(formatted_lines)

    def build_phase_context(
        self,
        project: Project,
        user_prompt: Optional[str] = None,
        system_message_override: Optional[str] = None,
    ) -> dict:
        template = get_prompt_template(project.phase)
        history = self.conversation_svc.get_history(project.project_id)
        history_text = self._format_history(history)
        project_details = self._format_project_details(project)
        unverified_checklist = self._format_unverified_checklist(project.project_id, project.phase)

        rag_chunks = self.rag.query(
            query_text=f"{project.name} {project.phase} requirements",
            top_k=5,
            where={"project_id": str(project.project_id)},
        )
        rag_text = self._format_chunks(rag_chunks)

        if system_message_override:
            system_message = system_message_override
        else:
            if history:
                instructions = (
                    f"Instructions for Follow-Up Discovery:\n"
                    f"1. ANALYZE PREVIOUS ANSWERS & PENDING CHECKLIST: Review conversation history AND the Unverified Quality Checklist Items below.\n"
                    f"2. IDENTIFY MISSING DETAILS & GAPS: Determine what specific details, edge cases, validation rules, or constraints for phase '{template['phase_name']}' are still missing or incomplete to fulfill the pending checklist items.\n"
                    f"3. OUTPUT TARGETED QUESTIONS: Generate 3 to 5 concise, numbered follow-up questions (1., 2., 3., 4., 5.) explicitly focused on obtaining those missing details.\n"
                    f"4. CRITICAL: Do NOT write long summaries, essays, or reports. Output ONLY 3 to 5 numbered questions."
                )
            else:
                instructions = (
                    f"Instructions for Initial Discovery:\n"
                    f"1. Review uploaded documents, project details, and Unverified Quality Checklist Items.\n"
                    f"2. Generate 3 to 5 concise, numbered discovery questions (1., 2., 3., 4., 5.) to satisfy the baseline quality items for phase '{template['phase_name']}'.\n"
                    f"3. CRITICAL: Do NOT write long summaries, essays, or reports. Output ONLY 3 to 5 numbered questions."
                )

            checklist_section = (
                f"Unverified Quality Checklist Targets for Current Phase ({template['phase_name']}):\n"
                f"{unverified_checklist}\n\n"
                if unverified_checklist
                else ""
            )

            system_message = f"""{template['system_instruction']}

{project_details}
Current Phase: {template['phase_name']} ({project.phase})
Phase Description: {template['description']}

{checklist_section}Conversation History:
{history_text if history_text else 'No conversation history recorded yet.'}

Relevant Uploaded Context & Documents:
{rag_text if rag_text else 'No source documents uploaded yet.'}

{instructions}"""

        final_user_prompt = (
            user_prompt
            if user_prompt
            else (
                template["followup_prompt"]
                if history
                else template["starting_prompt"]
            )
        )

        return {
            "system_message": system_message,
            "user_prompt": final_user_prompt,
        }

    def build_phase_check_context(
        self,
        project: Project,
        user_prompt: Optional[str] = None,
        system_message_override: Optional[str] = None,
    ) -> dict:
        template = get_prompt_template(project.phase)
        history = self.conversation_svc.get_history(project.project_id)
        phase_history = [m for m in history if m.phase == project.phase]
        history_text = self._format_history(phase_history)
        project_details = self._format_project_details(project)

        if system_message_override:
            system_message = system_message_override
        else:
            system_message = f"""You are a strict requirements completion evaluator for phase '{template['phase_name']}'.

Baseline Project Overview:
{project_details}

Discovery Phase Q&A History (Current Phase: '{project.phase}'):
{history_text if history_text else 'No Q&A conversation recorded yet for this phase.'}

Evaluation Rules:
1. Base your evaluation ONLY on the answers provided in the Discovery Phase Q&A History above.
2. Do NOT treat the baseline project problem statement as completed discovery answers.
3. {template['completion_check_prompt']}"""

        final_user_prompt = (
            user_prompt
            if user_prompt
            else template["completion_check_prompt"]
        )

        return {
            "system_message": system_message,
            "user_prompt": final_user_prompt,
        }

    def build_gatekeeper_context(
        self,
        project: Project,
        user_prompt: Optional[str] = None,
        system_message_override: Optional[str] = None,
    ) -> dict:
        template = get_prompt_template("gatekeeper")
        history = self.conversation_svc.get_history(project.project_id)
        history_text = self._format_history(history)
        project_details = self._format_project_details(project)

        if system_message_override:
            system_message = system_message_override
        else:
            system_message = f"""{template['system_instruction']}

{project_details}

Conversation History Across All Phases:
{history_text if history_text else 'No conversation recorded yet.'}

Evaluation Checklist & Instructions:
{template['starting_prompt']}"""

        final_user_prompt = (
            user_prompt if user_prompt else "Validate requirements completeness across all 4 pillars."
        )

        return {"system_message": system_message, "user_prompt": final_user_prompt}

    def _format_all_checklist(self, project_id: uuid.UUID) -> str:
        items = self.checklist_svc.get_or_create_project_checklist(project_id)
        if not items:
            return "No checklist items."

        lines = []
        for item in items:
            status_str = "VERIFIED" if (item.completed or item.status == "Completed") else "PENDING"
            line = f"• [{status_str}] [{item.category}] {item.title}: {item.description}"
            if item.notes:
                line += f" (BA Verification Notes: {item.notes})"
            lines.append(line)
        return "\n".join(lines)

    def build_stories_context(
        self,
        project: Project,
        user_prompt: Optional[str] = None,
        system_message_override: Optional[str] = None,
    ) -> dict:
        template = get_prompt_template("stories")
        history = self.conversation_svc.get_history(project.project_id)
        history_text = self._format_history(history)
        project_details = self._format_project_details(project)
        checklist_text = self._format_all_checklist(project.project_id)

        rag_chunks = self.rag.query(
            query_text=f"{project.name} user stories acceptance criteria",
            top_k=5,
            where={"project_id": str(project.project_id)},
        )
        rag_text = self._format_chunks(rag_chunks)

        if system_message_override:
            system_message = system_message_override
        else:
            system_message = f"""{template['system_instruction']}

{project_details}

Accumulated Requirements Conversation History:
{history_text if history_text else 'No conversation history available.'}

Verified BSA Quality Governance Matrix & BA Verification Notes:
{checklist_text}

Source Document Excerpts:
{rag_text if rag_text else 'None.'}

Formatting Instructions:
{template['starting_prompt']}"""

        final_user_prompt = (
            user_prompt if user_prompt else "Generate comprehensive user stories with acceptance criteria."
        )

        return {"system_message": system_message, "user_prompt": final_user_prompt}

    def _format_history(self, history, max_answer_length: int | None = None) -> str:
        if not history:
            return ""
        lines = []
        for msg in history:
            lines.append(f"Q: {msg.content}")
            if msg.answer:
                ans = msg.answer.strip()
                if max_answer_length and len(ans) > max_answer_length:
                    ans = ans[:max_answer_length] + "..."
                lines.append(f"A: {ans}")
            else:
                lines.append("A: [UNANSWERED]")
        return "\n".join(lines)

    def _format_chunks(self, chunks) -> str:
        if not chunks:
            return ""
        return "\n---\n".join([c["content"] for c in chunks])
