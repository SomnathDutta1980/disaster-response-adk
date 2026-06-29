from .database import SessionLocal
from .models import Incident
class IncidentRepository:
    def save(self,description,severity):
        db=SessionLocal();obj=Incident(description=description,severity=severity)
        db.add(obj);db.commit();db.refresh(obj);db.close();return obj
