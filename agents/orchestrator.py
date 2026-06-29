from .registry import AGENTS
class Orchestrator:
    pipeline=["incident","weather","shelter","medical","resource","alert"]
    def execute(self,c):
        for p in self.pipeline:c=AGENTS[p].run(c)
        return c
