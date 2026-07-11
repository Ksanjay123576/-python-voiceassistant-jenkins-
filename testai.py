from ai import ask_ai

while True:
    question = input("Ask: ")

    if question.lower() == "exit":
        break

    answer = ask_ai(question)

    print("\nAI:", answer)