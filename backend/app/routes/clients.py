import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session as DbSession

from app.database import get_db
from app.schemas.requests import ClientCreate, ClientResponse, ClientUpdate
from app.services.client_service import ClientService

router = APIRouter(prefix="/clients", tags=["clients"])


def get_client_service(db: DbSession = Depends(get_db)) -> ClientService:
    return ClientService(db)


@router.post("/", response_model=ClientResponse, status_code=201)
def create_client(data: ClientCreate, svc: ClientService = Depends(get_client_service)):
    """Create a new client organization profile."""
    return svc.create(data)


@router.get("/", response_model=list[ClientResponse])
def list_clients(
    limit: int = 50, offset: int = 0, svc: ClientService = Depends(get_client_service)
):
    """List all client organization profiles."""
    return svc.list(limit=limit, offset=offset)


@router.get("/{client_id}", response_model=ClientResponse)
def get_client(client_id: uuid.UUID, svc: ClientService = Depends(get_client_service)):
    """Get details for a specific client profile by ID."""
    client = svc.get(client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    return client


@router.put("/{client_id}", response_model=ClientResponse)
def update_client(
    client_id: uuid.UUID,
    data: ClientUpdate,
    svc: ClientService = Depends(get_client_service),
):
    """Update a client profile (name or default output template)."""
    client = svc.update(client_id, data)
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    return client


@router.delete("/{client_id}", status_code=204)
def delete_client(client_id: uuid.UUID, svc: ClientService = Depends(get_client_service)):
    """Delete a client profile and cascade purge all associated projects & data."""
    if not svc.delete(client_id):
        raise HTTPException(status_code=404, detail="Client not found")
