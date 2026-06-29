from .base import MCPServer
class WeatherMCP(MCPServer):
    def call(self,location:str):
        return {"location":location,"forecast":"clear","risk":"low"}
