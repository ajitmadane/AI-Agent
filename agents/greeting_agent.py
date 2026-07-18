def greeting_agent(state):

    state["answer"] = (
        "Hello! 👋\n\n"
        "I'm your AI Medical Information Assistant.\n"
        "I can help you with:\n\n"
        "• Common symptoms\n"
        "• General precautions\n"
        "• Healthy habits\n"
        "• Wellness tips\n\n"
        "How can I help you today?"
    )

    return state