from typing import List, Dict, Any
from toolkit import registry

class ToolRouter:

    def __init__(self):
        self.registry = registry


    def get_available_tools(self) -> List[Dict[str, any]]:
       return self.registry.get_all_desc()
    
    def execute_tool_call(self, tool_call: Dict[str, Any]) -> Dict[str, any]:

        # Accept multiple possible tool_call shapes coming from different LLM providers
        # Examples:
        #  {"function": {"name": "foo", "arguments": {...}}}
        #  {"name": "foo", "arguments": {...}}
        #  {"tool": {"name": "foo", "arguments": {...}}}
        try:
            if isinstance(tool_call, dict) and "function" in tool_call:
                function_def = tool_call.get("function", {})
            elif isinstance(tool_call, dict) and "tool" in tool_call:
                function_def = tool_call.get("tool", {})
            elif isinstance(tool_call, dict) and "name" in tool_call:
                function_def = {"name": tool_call.get("name"), "arguments": tool_call.get("arguments", {})}
            else:
                function_def = tool_call if isinstance(tool_call, dict) else {}

            tool_name = (function_def.get("name") or "").strip()
            arguments = function_def.get("arguments") or {}

            if not tool_name:
                # Provide helpful debug info instead of raising raw exceptions
                print(f"[Tool Router] Received malformed tool_call: {tool_call}")
                return {"role": "tool", "content": "Error: tool name missing in tool call", "name": ""}

            print(f"[Tool Router] Executing tool: {tool_name} with args: {arguments}")
            result = self.registry.execute_tool(tool_name, arguments)

            return {
                "role": "tool",
                "content": str(result),
                "name": tool_name,
            }

        except Exception as e:
            print(f"[Tool Router] Exception while executing tool call {tool_call}: {e}")
            return {"role": "tool", "content": f"Error executing tool: {e}", "name": ""}
    

    def process_tool_calls(self, tool_calls: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        results = []
        for call in tool_calls:
            results.append(self.execute_tool_call(call))
        
        return results

