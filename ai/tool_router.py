from typing import List, Dict, Any
from toolkit import registry

class ToolRouter:

    def __init__(self):
        self.registry = registry


    def get_available_tools(self) -> List[Dict[str, any]]:
       return self.registry.get_all_desc()
    
    def execute_tool_call(self, tool_call: Dict[str, Any]) -> Dict[str, any]:

        function_def = tool_call.get("function", {})
        tool_name = function_def.get("name")
        arguments = function_def.get("arguments", {})

        print(f"[Tool Router] Executing tool: {tool_name} with args: {arguments}")

        result = self.registry.execute_tool(tool_name, arguments)
        return {
            "role": "tool",
            "content": str(result),
            "name": tool_name
        }
    

    def process_tool_calls(self, tool_calls: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        results = []
        for call in tool_calls:
            results.append(self.execute_tool_call(call))
        
        return results

