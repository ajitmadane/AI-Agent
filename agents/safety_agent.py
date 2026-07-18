EMERGENCY_KEYWORDS = [
    "chest pain",
    "difficulty breathing",
    "heart attack",
    "stroke",
    "unconscious",
    "severe pain",
    "severe bleeding",
    "blood vomiting",
    "seizure",
    "high fever",
    "loss of vision",
    "loss of consciousness"
]


def safety_agent(state):

    question = state["question"].lower()
    answer = state["answer"]

    if any(keyword in question for keyword in EMERGENCY_KEYWORDS):

        warning = (
            "\n\n⚠️ Your symptoms may require immediate medical attention.\n"
            "Please consult a qualified healthcare professional or visit the nearest hospital immediately."
        )

    else:

        warning = (
            "\n\nℹ️ This information is for educational purposes only.\n"
            "If your symptoms worsen or persist, consult a healthcare professional."
        )

    state["answer"] = answer + warning

    return state