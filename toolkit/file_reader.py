import os
from typing import Dict, Any
from .base import BaseTool

class FileReaderTool(BaseTool):

    @property
    def name(self) -> str:
        return "File Reader"
    

    @property
    def desc(self) -> str:
        return "Reads a file and answers related questions to it"
    
    @property
    def parameters(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Absolute or relative path to the file to read"
                }
            },
            "required": ["file_path"]
        }
    

    def execute(self, file_path: str, **kwargs) -> Any:
        if not os.path.exists(file_path):
            return f"Error file path does not exists"
        
        try:
            with open(file_path, "r", encoding= "utf-8") as f:
                content = f.read()

            max_chars  = 4000
            if len(content) > max_chars:
                return f"Content of {file_path} (truncated): \n {content[:max_chars]}....\n[Truncated]"
            
            return f"Content of {file_path}:\n{content}"
        
        except Exception as e:
            return f"Error reading file {file_path}: {e}"