# Scaffold for future RAG implementation

from typing import List
from ollama import Client
from config import OLLAMA_BASE_URL, OLLAMA_MODEL, OLLAMA_EMBEDDING_MODEL

def generate_embeddings(texts: List[str]) -> List[List[float]]:

    client= Client(host= OLLAMA_BASE_URL)
    embeddings = []

    for text in texts:
        try:
            response = client.embeddings(
                model= OLLAMA_EMBEDDING_MODEL,
                prompt= text
            )
            embeddings.append(response["embedding"])

        except Exception as e:
            if "does not support embeddings" in str(e):
                raise RuntimeError(
                    f"The model '{OLLAMA_EMBEDDING_MODEL}' does not support embeddings or is not installed"
                    f"Please run 'ollama pull {OLLAMA_EMBEDDING_MODEL} in terminal"
                ) from e
            raise e
        
    return embeddings