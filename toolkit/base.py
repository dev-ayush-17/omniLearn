"""
This provides the interface for the tools we will be using 
Each tool has Name, Description, Input schema and execution
"""

from abc import ABC, abstractmethod
from typing import Any, Dict

class BaseTool(ABC):
    
    # describing the properties of the tools
    @property
    @abstractmethod
    def name(self) -> str:
        """
        Unique name of the tool
        """
        pass

    @property
    @abstractmethod
    def desc(self) -> str:
        """
        Description about the tool
        """
        pass

    @property
    @abstractmethod
    def parameters(self) -> Dict[str, any]:
        """
        JSON Schema describing the tool's inputs.
        """
        pass


    @abstractmethod
    def execute(self, **kwargs) -> Any:
        """
        Executes the tool. kwargs are the arguements llm passes
        """
        pass

    
    def get_definition(self) -> Dict[str, Any]:
        """
        returns the tool definition in the format expected by function calling
        """
        # Return a plain function definition matching typical function-calling schemas
        return {
            "name": self.name,
            "description": self.desc,
            "parameters": self.parameters,
        }

