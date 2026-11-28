from app.core.database import initialize
from app.rag.ingest import ingest_folder

if __name__ == "__main__":
    initialize()
    total = ingest_folder("knowledge")
    print(f"Indexed {total} knowledge chunks.")
