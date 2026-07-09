import uuid
try:
    import PyPDF2
    PDF_SUPPORT = True
except ImportError:
    PDF_SUPPORT = False

from .vector_store import get_vector_store
from .embeddings import generate_embeddings

def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200) -> list[str]:

    start = 0
    chunks = []

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start: end])
        start += chunk_size - overlap

    return chunks


def ingest_document(file_path: str, fileName: str) -> str:

    if not PDF_SUPPORT:
        return "Error: PyPDF2 is not installed"
    

    try:
        text = ""
        with open(file_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)

            for page in reader.pages:
                text += page.extract_text() + "\n"

        if not text.strip():
            return f"Warning: No text could be extracted from {fileName}"
        
        chunks = chunk_text(text)

        embeddings = generate_embeddings(chunks)

        collection = get_vector_store()

        ids = [str(uuid.uuid4()) for _ in chunks]

        metadata = [{"source": fileName, "chunk_index": i} for i in range(len(chunks))]

        collection.add(
            ids = ids, 
            embeddings= embeddings,
            documents= chunks,
            metadatas= metadata
        )

        return f"Successfully ingested {fileName} ({len(chunks)} chunks stored)"

    except Exception as e:
        return f"Failed to ingest {fileName}: {str(e)}"