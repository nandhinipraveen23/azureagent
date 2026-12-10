
from agents.master_agent import ask_master_assistant


questions = [

    "Who is the highest paid employee?",

    "How many employees are there?",

    "Show all IT employees",

    "How many annual leaves are available?",

    "What is the work from home policy?",

    "How many sick leaves are available?",

    "What is the reimbursement policy?",

    "Tell me about Python programming"

]


for question in questions:

    print("\n" + "=" * 60)

    print("QUESTION:", question)

    print("=" * 60)

    result = ask_master_assistant(question)

    print("\nSELECTED ROUTE:", result["route"])

    print("\nAI ANSWER:")

    print(result["answer"])

    print("\nSOURCES:")

    for source in result["sources"]:

        print(
            source["source"],
            "Page:",
            source["page"]
        )
