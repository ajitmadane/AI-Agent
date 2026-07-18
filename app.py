from graph import app


def main():

    print("=" * 60)
    print("🏥 AI Medical Information Assistant")
    print("Type 'exit' to quit")
    print("=" * 60)

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":
            print("\nGoodbye! Stay healthy. 👋")
            break

        initial_state = {
            "question": question,
            "intent": "",
            "context": "",
            "warning": "",
            "answer": ""
        }

        result = app.invoke(initial_state)

        print("\nAssistant:")
        print(result["answer"])


if __name__ == "__main__":
    main()