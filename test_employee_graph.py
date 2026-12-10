from graph.employee_graph import ask_employee_assistant


questions = [
    "Who is the highest-paid employee?",
    "How many employees are there?",
    "Show all IT employees",
    "What is the average salary?",
    "Show employees in Chennai",
    "Give me department-wise salary details"
]


for question in questions:

    print("\n" + "=" * 60)

    print("USER QUESTION:")
    print(question)

    result = ask_employee_assistant(question)

    print("\nAI ANSWER:")
    print(result["answer"])