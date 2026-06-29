from .base import BaseAgent

class WeatherAgent(BaseAgent):
    name="weather"
    def process(self, context):
        context["weather"]={"condition":"clear","risk":"low"}
        return context
