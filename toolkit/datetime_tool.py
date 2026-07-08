from datetime import datetime
from typing import Dict, Any
from .base import BaseTool

class DateTimeTool(BaseTool):

    @property
    def name(self) -> str:
        return "Current Date Time"
    
    @property
    def desc(self) -> str:
        return "Returns the current date and time"
    
    @property
    def parameters(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "format": {
                    "type": "string",
                    "description": "Optional format string. If not provided, default is used"
                }
            }
        }
    

    def execute(self, format: str = "%Y-%m-%d %H:%M:%S", **kwargs) -> Any:
        try:
            now = datetime.now()
            return f"The current date time is: {now.strftime(format)}"
        except Exception as e:
            return f"Error getting datetime: {e}"
        