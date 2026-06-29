from fastapi import APIRouter
from mcp.sms import SMSMCP
router=APIRouter(prefix="/alerts")
sms=SMSMCP()
@router.post("/")
def send(phone:str,message:str):
    return sms.call(phone,message)
