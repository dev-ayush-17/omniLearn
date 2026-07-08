from typing import List, Dict, Any
from .llm import LLMService
from .tool_router import ToolRouter

class Agent:

    def __init__(self):
        self.llm_provider = LLMService()
        self.tool_router = ToolRouter()


    def _execute_loop(self, messages: List[Dict[str, Any]]) -> Dict[str, Any]:

        tools = self.tool_router.get_available_tools()

        MAX_ITERATIONS = 5

        for i in range(MAX_ITERATIONS):

            response = self.llm_provider.chat(messages= messages, tools= tools)
            message = response.get('message', {})

            messages.append(message)

            if 'tool_calls' in message and message['tool_calls']:
                tool_calls = message['tool_calls']

                tool_response = self.tool_router.process_tool_calls(tool_calls)
                messages.extend(tool_response)

            else:
                return message
            
        fallback = {"role": "assistant", "content": "answer generation failed"}
        messages.append(fallback)
        return fallback
    

    def run(self, conversation_history: List[Dict[str, Any]]) -> str:

        working_history = conversation_history.copy()
        final_answer  = self._execute_loop(working_history)

        return final_answer.get('content', '')