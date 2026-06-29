from .base import BaseAgent
from skills.shelters import best
class ShelterAgent(BaseAgent):
    name="shelter"
    def process(self,c):
        c["shelter"]=best();return c
