from .base import BaseAgent

class IncidentAgent(BaseAgent):
    name="incident"
    def process(self, context):
        text=context.get("description","").lower()
        if any(k in text for k in ("flood","fire","earthquake")):
            context["severity"]="high"
        else:
            context["severity"]="medium"
        context["type"]="emergency"
        return context
