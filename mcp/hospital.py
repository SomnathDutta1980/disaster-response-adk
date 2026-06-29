from .base import MCPServer
class HospitalMCP(MCPServer):
    def call(self):
        return {"hospital":"City Hospital","beds":15}
