from typing_extensions import TypedDict


class AgentState(TypedDict):
    question: str
    intent: str
    context: str
    warning: str
    answer: str