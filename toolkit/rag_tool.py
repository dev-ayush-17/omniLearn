from typing import Dict, Any
from .base import BaseTool
from rag import retrieve_context

class RAGTool(BaseTool):
    """
    A tool that allows the LLM to search the vector knowledge base (RAG).
    When the user asks about uploaded documents, the agent should use this tool.
    """

    @property
    def name(self) -> str:
        return "search_knowledge_base"

    @property
    def desc(self) -> str:
        return "Searches the vector knowledge base for information from uploaded PDFs and documents. Use this to answer questions about the user's documents."

    @property
    def parameters(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query to look for in the knowledge base."
                }
            },
            "required": ["query"]
        }

    def execute(self, query: str, **kwargs) -> Any:
        # We call the retrieval pipeline we built in the rag module
        context = retrieve_context(query)
        
        # We return this context to the LLM. The LLM will then read it and formulate an answer.
        return f"Found the following information in the knowledge base:\n\n{context}"
