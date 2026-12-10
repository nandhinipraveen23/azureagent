from rag.vector_store import get_vector_store

vector_store = get_vector_store()

# Get all stored records
existing = vector_store.get()

ids = existing.get("ids", [])

print("Existing records:", len(ids))

if ids:
    vector_store.delete(ids=ids)

print("ChromaDB cleared successfully!")