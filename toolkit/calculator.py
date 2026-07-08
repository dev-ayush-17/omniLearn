from typing import Dict, Any
from .base import BaseTool

class CalculatorTool(BaseTool):

    @property
    def name(self) -> str:
        return "calculator"
    

    @property
    def desc(self) -> str:
        return "Calculates and returns answers for mathematical expressions"
    

    @property
    def parameters(self):
        return {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Mathematical expression to evaluate"
                }
            },
            "required": ["expression"]
        }
    

    def execute(self, expression: str, **kwargs) -> Any:
        try:
            allowed_names = {"__builtins__": None}

            result = eval(expression, allowed_names, {})
            return f"Result of '{expression}' is {result}"
        
        except Exception as e:
            return f"Failed to evaluate expression: {e}"
