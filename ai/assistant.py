from ai.llm import chat
from config import SYSTEM_PROMPT

"""
Handles the conversation between the LLM and the user
"""

class StudentAssistant:

    def __init__(self):
        self.chat_history = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            }
        ]

    def send_message(self, user_message: str) -> str:
        self.chat_history.append(
            {
                "role": "user",
                "content": user_message
            }
        )

        assistant_response = chat(self.chat_history)

        self.chat_history.append(
            {
                "role": "assistant",
                "content": assistant_response
            }
        )

        return assistant_response
    
    def get_chat_history(self):
        return self.chat_history
    
    def clear_chat_history(self):
        self.chat_history = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            }
        ]