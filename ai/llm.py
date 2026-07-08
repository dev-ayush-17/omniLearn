from ollama import Client

from config import (
    OLLAMA_HOST,
    MODEL_NAME,
    TEMPERATURE,
    SYSTEM_PROMPT
)

client = Client(host= OLLAMA_HOST)

def chat(messages: list) -> str:
    """
    Sends user message to the llm and returns with the llm response 
    """
    
    response = client.chat(
        model= MODEL_NAME,
        messages= messages,
        options= {
            "temperature": TEMPERATURE
        },
    )


    return response["message"]["content"]