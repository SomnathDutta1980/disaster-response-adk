from .base import BaseAgent
class MedicalAgent(BaseAgent):
    def process(self,c):
        c["hospital"]={"name":"City Hospital","beds":15};return c
