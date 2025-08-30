from .base import Agent
from typing import Dict

class SupervisorAgent(Agent):
    name = "supervisor"

    def act(self, **kwargs) -> Dict:
        return {"ok": True, "summary": kwargs}
