from langchain_community.vectorstores import Chroma
from config import CHROMA_PATH
from modules.embedder import get_embeddings

def create_vector_store(chunks):
    embeddings = get_embeddings()
    db = Chroma.from_documents(
        chunks,
        embedding=embeddings,
        persist_directory=CHROMA_PATH
    )
    db.persist()
    return db

def load_vector_store():
    embeddings = get_embeddings()
    return Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embeddings
    )

def get_retriever():
    db = load_vector_store()
    return db.as_retriever(search_kwargs={"k": 3})