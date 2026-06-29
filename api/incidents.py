from fastapi import APIRouter
from api.models import IncidentRequest
from agents.orchestrator import Orchestrator
router=APIRouter(prefix="/incidents",tags=["incidents"])
orch=Orchestrator()
@router.post("/")
def create(req:IncidentRequest):
    return orch.execute(req.model_dump())
