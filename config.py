import os
from dotenv import load_dotenv

load_dotenv()

PDF_PATH = "data/RAG_Customer_Support_Assistant1.pdf"
CHROMA_PATH = "db"

MODEL_NAME = "all-MiniLM-L6-v2"

GROQ_API_KEY = os.getenv("GROQ_API_KEY")