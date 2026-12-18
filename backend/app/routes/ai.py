from fastapi import APIRouter, Depends, HTTPException

from app.schemas.requests import CompleteRequest, CompleteResponse, EmbedRequest, EmbedResponse
from app.services.ai_service import AiService

router = APIRouter(prefix="/ai", tags=["testing"])


def get_ai_service() -> AiService:
    return AiService()


@router.post("/complete", response_model=CompleteResponse)
async def complete(
    data: CompleteRequest,
    svc: AiService = Depends(get_ai_service),
):
    try:
        result = await svc.complete(prompt=data.prompt, system_message=data.system_message)
    except Exception as e:
        msg = str(e)
        if "404" in msg:
            raise HTTPException(
                status_code=503,
                detail=f"Model '{svc.model}' is not available yet. It may still be downloading.",
            )
        raise HTTPException(status_code=502, detail=f"LLM request failed: {msg}")
    return CompleteResponse(**result)


@router.post("/embed", response_model=EmbedResponse)
async def embed(
    data: EmbedRequest,
    svc: AiService = Depends(get_ai_service),
):
    try:
        embedding = await svc.embed(text=data.text)
    except Exception as e:
        msg = str(e)
        if "404" in msg:
            raise HTTPException(
                status_code=503,
                detail=f"Embedding model '{svc.embedding_model}' is not available yet. It may still be downloading.",
            )
        raise HTTPException(status_code=502, detail=f"Embedding request failed: {msg}")
    return EmbedResponse(embedding=embedding, model=svc.embedding_model)
