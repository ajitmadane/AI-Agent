def fallback_agent(state):

    state["answer"] = (
        "I'm an AI Medical Information Assistant.\n\n"
        "I can answer general questions about symptoms, "
        "healthy habits, precautions, and wellness.\n\n"
        "Please ask a health-related question."
    )

    return state