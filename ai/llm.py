from typing import List, Dict, Any, Generator
from ollama import Client
from config import OLLAMA_BASE_URL, OLLAMA_MODEL

class LLMService:
    
    def __init__(self):
        self.client = Client(host= OLLAMA_BASE_URL)
        self.model = OLLAMA_MODEL

    
    def chat(self, messages: List[Dict[str, any]], tools: List[Dict[str, any]]= None) -> Dict[str, any]:

        response = self.client.chat(
            model = self.model,
            messages = messages,
            tools = tools,
            stream = False
        )

        return response
    

    def chat_stream(self, messages: List[Dict[str, Any]], tools: List[Dict[str, Any]] = None) -> Generator:
        stream = self.client.chat(
            model = self.model,
            messages = messages,
            tools = tools,
            stream = True
        )

        return stream