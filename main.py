from modules.loader import load_documents
from modules.chunker import split_documents
from modules.retriever import create_vector_store
from graph.workflow import build_graph

def setup_db():
    docs = load_documents()
    chunks = split_documents(docs)
    create_vector_store(chunks)

def main():
    print("1. Setup DB")
    print("2. Ask Question")
    
    choice = input("Select option: ")

    if choice == "1":
        setup_db()
        print("Database created!")
    
    elif choice == "2":
        app = build_graph()

        while True:
            query = input("\nAsk: ")
            result = app.invoke({"query": query})
            print("\nFinal Answer:", result["response"])

if __name__ == "__main__":
    main()