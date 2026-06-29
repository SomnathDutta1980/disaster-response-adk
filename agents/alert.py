from .base import BaseAgent
class AlertAgent(BaseAgent):
    def process(self,c):
        c["alert"]=f"[{c['priority']}] Dispatch resources"
        return c
