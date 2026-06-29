from fastapi import APIRouter
router=APIRouter(prefix="/reports")
@router.get("/{incident_id}")
def get_report(incident_id:int):
    return {"incident":incident_id,"status":"completed"}
