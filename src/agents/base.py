from typing import Any, Dict

class Agent:
    name: str = "agent"

    def __init__(self):
        pass

    def act(self, **kwargs) -> Dict[str, Any]:
        raise NotImplementedError

    def observe(self, event: Dict[str, Any]) -> None:
        pass
