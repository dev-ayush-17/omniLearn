from typing import List, Dict, Type, Any
from .base import BaseTool


class ToolRegistry:
    def __init__(self):
        self._tools: Dict[str, BaseTool] = {}

    def register(self, tool: BaseTool):
        self._tools[tool.name] = tool

    def get_tool(self, name: str) -> BaseTool:
        
        if name not in self._tools:
            raise ValueError(f"Tool '{name}' not registered")
        
        return self._tools[name]
    
    def get_all_desc(self) -> List[Dict[str, Any]]:
        return [tool.get_definition for tool in self._tools.values()]
    
    def execute_tool(self, name: str, kwargs: Dict[str, Any]) -> Any:
        tool = self.get_tool(name)
        try:
            return tool.execute(kwargs)
        except Exception as error:
            return f"Error executing tool '{name}': {str(error)}"
        
registry = ToolRegistry()