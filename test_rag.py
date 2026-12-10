from pathlib import Path

from rag.ingest import ingest_pdf
from rag.retriever import ask_hr_question


# Sample PDF location
pdf_path = (
    Path("data")
    / "hr_documents"
    / "HR_Policy.pdf"
)


# Step 1: Load PDF and store chunks
print("\n========== PDF INGESTION ==========")

total_chunks = ingest_pdf(pdf_path)

print("Chunks stored:", total_chunks)


# Step 2: Ask a question
print("\n========== RAG QUESTION ==========")

question = "How many annual leaves are available?"

print("Question:", question)


# Step 3: Retrieve and generate answer
result = ask_hr_question(question)


print("\n========== AI ANSWER ==========")

print(result["answer"])


print("\n========== SOURCES ==========")

for source in result["sources"]:

    print(
        source["source"],
        "Page:",
        source["page"]
    )