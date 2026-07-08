from typing import List, Dict, Any
from .agent import Agent
from prompts import SYSTEM_PROMPT

class StudentAssistant:

    def __init__(self):
        self.agent = Agent()


    def process_chat(self, user_message: str, history: List[Dict[str, Any]]) -> str:

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

        for message in history:
            messages.append(
                {
                    "role": message["role"],
                    "content": message["content"]
                }
            )

        messages.append(
            {
                "role": "user",
                "content": user_message
            }
        )

        response = self.agent.run(messages)

        return response