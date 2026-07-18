from utils.llm import llm
from prompts.medical_prompt import MEDICAL_PROMPT


def medical_agent(state):

    question = state["question"]

    messages = [
        ("system", MEDICAL_PROMPT),
        ("human", question)
    ]

    response = llm.invoke(messages)

    state["answer"] = response.content

    return state