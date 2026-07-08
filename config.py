"""
Applicaation configuation 

This files serves the purpose of abstraction layer for the app settings like the ai model, server, url etc.
"""

# Ollama Configurations 

OLLAMA_HOST = "http://localhost:11434" 

MODEL_NAME = "qwen3:4b"


# Model Parameters

TEMPERATURE = 0.7

MAX_TOKENS = 1024


# Application configurations

SYSTEM_PROMPT = (
    "You are an AI Student Assistant."
    "Help students learn by giving clear, accurate, and educational explanations."
)