from abc import ABC, abstractmethod

class BaseAgent(ABC):
    name="base"
    def run(self, context:dict)->dict:
        return self.process(context)

    @abstractmethod
    def process(self, context:dict)->dict:
        pass
