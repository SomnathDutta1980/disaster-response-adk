from pydantic import BaseModel
class IncidentRequest(BaseModel):
    description:str
    affected:int=1
    location:str="Unknown"
class IncidentResponse(BaseModel):
    severity:str
    priority:int
    alert:str
