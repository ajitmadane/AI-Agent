from langgraph.graph import StateGraph, START, END

from state import AgentState

from agents.intent_agent import intent_agent
from agents.greeting_agent import greeting_agent
from agents.medical_agent import medical_agent
from agents.safety_agent import safety_agent
from agents.fallback_agent import fallback_agent

# Create Graph
graph = StateGraph(AgentState)


# Add Nodes
graph.add_node("intent_agent", intent_agent)
graph.add_node("greeting_agent", greeting_agent)
graph.add_node("medical_agent", medical_agent)
graph.add_node("safety_agent", safety_agent)
graph.add_node("fallback_agent", fallback_agent)


# Route Function
def route_intent(state):

    intent = state["intent"].strip().lower()

    if intent == "greeting":
        return "greeting"

    elif intent == "medical":
        return "medical"

    else:
        return "fallback"


# Start
graph.add_edge(START, "intent_agent")


# Conditional Routing
graph.add_conditional_edges(
    "intent_agent",
    route_intent,
    {
        "greeting": "greeting_agent",
        "medical": "medical_agent",
        "fallback": "fallback_agent",
    },
)


# Medical Flow
graph.add_edge("medical_agent", "safety_agent")
graph.add_edge("safety_agent", END)


# Fallback Flow
graph.add_edge("fallback_agent", END)

#greeting flow
graph.add_edge("greeting_agent", END)


# Compile Graph
app = graph.compile()