from typing import List, Dict, Type, Any
from .base import BaseTool


class ToolRegistry:
    def __init__(self):
        self._tools: Dict[str, BaseTool] = {}

    def register(self, tool: BaseTool):
        self._tools[tool.name] = tool

    def get_tool(self, name: str) -> BaseTool:
        if not name or not isinstance(name, str):
            raise ValueError(f"Tool name must be a non-empty string. Got: {name!r}")

        key = name.strip()

        # Direct match
        if key in self._tools:
            return self._tools[key]

        # Case-insensitive match
        for registered_name in self._tools.keys():
            if registered_name.lower() == key.lower():
                return self._tools[registered_name]

        # Try replacing spaces/underscores
        norm = key.replace(" ", "_").lower()
        for registered_name in self._tools.keys():
            if registered_name.replace(" ", "_").lower() == norm:
                return self._tools[registered_name]

        available = ", ".join(list(self._tools.keys()))
        raise ValueError(f"Tool '{name}' not registered. Available: {available}")
    
    def get_all_desc(self) -> List[Dict[str, Any]]:
        return [tool.get_definition() for tool in self._tools.values()]
    
    def execute_tool(self, name: str, kwargs: Dict[str, Any]) -> Any:
        tool = self.get_tool(name)
        try:
            # Unpack kwargs when calling the tool so named parameters map correctly
            return tool.execute(**(kwargs or {}))
        except Exception as error:
            return f"Error executing tool '{name}': {str(error)}"
        
registry = ToolRegistry()