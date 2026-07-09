from typing import Dict, Any
from .base import BaseTool
import requests, json, os
from config import OLLAMA_BASE_URL, OLLAMA_MODEL


class SummarizerTool(BaseTool):

    @property
    def name(self) -> str:
        return "Summarise_text"
    
    @property
    def desc(self) -> str:
        return "Summarizes a long piece of text into a concise summary"
    
    @property
    def parameters(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "text": {
                    "type": "string",
                    "description": "The text content that needs to be summarised"
                }
            },
            "required": ["text"]
        }
    

    def execute(self, text: str, **kwargs) -> Any:
        prompt = f"Please provide a concise summary of the following text:\n\n{text}"
        payload = {
            "model" : OLLAMA_MODEL,
            "prompt" : prompt,
            "stream" : False
        }

        try:
            response = requests.post(f"{OLLAMA_BASE_URL}/api/generate", json= payload)
            response.raise_for_status()
            data = response.json()
            return data.get("response", "No summary generated")
        
        except Exception as error:
            return f"Error summarizing text: {error}"
