from .base import MCPServer
class MapsMCP(MCPServer):
    def call(self,origin:str,destination:str):
        return {"route":[origin,destination],"status":"safe"}
