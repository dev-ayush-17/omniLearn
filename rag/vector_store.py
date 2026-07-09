import chromadb
from config import CHROMA_PERSIST_DIRECTORY

def get_vector_store():

    client = chromadb.PersistentClient(path = CHROMA_PERSIST_DIRECTORY)

    collectionn = client.get_or_create_collection(
        name= "student_knowledge_base",
        metadata= {"hnsw:space": "cosine"}
    )

    return collectionn