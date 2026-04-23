from langchain_community.embeddings import HuggingFaceEmbeddings
from config import MODEL_NAME

def get_embeddings():
    return HuggingFaceEmbeddings(model_name=MODEL_NAME)