from .vector_store import get_vector_store
from .embeddings import generate_embeddings

def retrieve_context(query: str, top_k: int = 3) -> str:
    
    try:

        query_embedding = generate_embeddings([query])[0]

        collection = get_vector_store()
        results = collection.query(
            query_embeddings= [query_embedding],
            n_results= top_k
        )

        document = results.get('documents', [[]])[0]
        metadatas =  results.get('metadatas', [[]])[0]

        if not document:
            return "No relevant information found in knowledge base"
        
        context_parts = []

        for doc, meta in zip(document, metadatas):
            source = meta.get("source", "Unknown Document")
            context_parts.append(f"---From: {source}---\n{doc}")

        return "\n\n".join(context_parts)
    
    except Exception as e:
        return f"Error retrieving context: {str(e)}"