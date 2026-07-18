from utils.llm import llm
from prompts.intent_prompt import INTENT_PROMPT


def intent_agent(state):

    question = state["question"]

    messages = [
        ("system", INTENT_PROMPT),
        ("human", question)
    ]

    response = llm.invoke(messages)

    state["intent"] = response.content.strip()

    return state