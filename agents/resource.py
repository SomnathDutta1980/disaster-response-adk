from .base import BaseAgent
from skills.priority import calculate_priority
from skills.allocation import allocate
class ResourceAgent(BaseAgent):
    def process(self,c):
        score=calculate_priority(c.get("severity","low"),c.get("affected",1))
        c["priority"]=score
        c["resources"]=allocate(score)
        return c
