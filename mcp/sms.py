from .base import MCPServer
class SMSMCP(MCPServer):
    def call(self,number,msg):
        return {"sent":True,"number":number,"message":msg}
