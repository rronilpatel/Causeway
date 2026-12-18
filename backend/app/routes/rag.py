import uuid

from fastapi import APIRouter, Depends, File, UploadFile

from app.schemas.requests import (
    DocumentUploadResponse,
    ProjectDocumentItem,
    ProjectDocumentsResponse,
    QueryRequest,
    QueryResponse,
    SourceChunk,
)
from app.services.document_parser import get_doc_type, parse_and_chunk
from app.services.rag_service import RagService

router = APIRouter(prefix="/rag", tags=["rag"])
testing_router = APIRouter(prefix="/rag", tags=["testing"])


def get_rag_service() -> RagService:
    return RagService()


@router.get("/documents/{project_id}", response_model=ProjectDocumentsResponse)
def list_documents(
    project_id: uuid.UUID,
    svc: RagService = Depends(get_rag_service),
):
    docs = svc.list_project_documents(str(project_id))
    items = [ProjectDocumentItem(**d) for d in docs]
    return ProjectDocumentsResponse(project_id=project_id, documents=items)


@router.post("/upload", response_model=DocumentUploadResponse)
def upload_document(
    project_id: uuid.UUID,
    file: UploadFile = File(...),
    svc: RagService = Depends(get_rag_service),
):
    content = file.file.read()
    doc_type = get_doc_type(file.filename)
    chunks = parse_and_chunk(content, file.filename)

    if not chunks:
        return DocumentUploadResponse(
            status="error",
            document_id="",
            filename=file.filename,
            doc_type=doc_type,
            chunk_count=0,
        )

    base_id = f"{project_id}-{uuid.uuid4().hex[:8]}"
    ids = [f"{base_id}-chunk-{c['chunk_index']}" for c in chunks]
    documents = [c["text"] for c in chunks]
    metadatas = [
        {
            "project_id": str(project_id),
            "filename": file.filename,
            "doc_type": doc_type,
            "chunk_index": c["chunk_index"],
            "total_chunks": len(chunks),
            "document_id": base_id,
        }
        for c in chunks
    ]

    result = svc.add_documents(
        documents=documents,
        metadatas=metadatas,
        ids=ids,
    )

    return DocumentUploadResponse(
        status="uploaded",
        document_id=base_id,
        filename=file.filename,
        doc_type=doc_type,
        chunk_count=result["added"],
    )


@router.delete("/documents/{project_id}/{document_id}")
def delete_document(
    project_id: uuid.UUID,
    document_id: str,
    svc: RagService = Depends(get_rag_service),
):
    """Delete a specific document and its vector chunks from RAG storage."""
    svc.delete_document(str(project_id), document_id)
    return {"status": "deleted", "document_id": document_id}


# ── Testing & Internal Utilities ───────────────────────
@testing_router.post("/query", response_model=QueryResponse)
def query_documents(
    data: QueryRequest,
    project_id: uuid.UUID,
    svc: RagService = Depends(get_rag_service),
):
    results = svc.query(
        query_text=data.question,
        top_k=data.top_k,
        where={"project_id": str(project_id)},
    )
    sources = [
        SourceChunk(
            content=r["content"],
            metadata=r["metadata"],
            distance=r["distance"],
        )
        for r in results
    ]
    context = (
        "\n\n---\n\n".join([s.content for s in sources])
        if sources
        else "No relevant documents found."
    )
    answer = f"Based on the uploaded documents:\n\n{context}"
    return QueryResponse(answer=answer, sources=sources)


@testing_router.delete("/documents/{project_id}", status_code=204)
def delete_project_documents(
    project_id: uuid.UUID,
    svc: RagService = Depends(get_rag_service),
):
    """Bulk delete ALL documents and vector chunks for a project (internal test tool)."""
    svc.delete_project_documents(str(project_id))
