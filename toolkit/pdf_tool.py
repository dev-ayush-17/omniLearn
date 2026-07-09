import os 
from typing import Dict, Any
from .base import BaseTool

try:
    import PyPDF2 
    PDF_SUPPORT = True
except ImportError:
    PDF_SUPPORT = False


class PDFTool(BaseTool):

    @property
    def name(self) -> str:
        return "Read PDF"
    

    @property
    def desc(self) -> str:
        return "Reads and extracts text from a PDF file. Use this when user asks about a pdf document"
    
    @property
    def parameters(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the pdf file"
                }
            },
            "required": ["file_path"]
        }
    

    def execute(self, file_path:str, **kwargs) -> Any:
        if not PDF_SUPPORT:
            return "Error: PyPDF2 is not installed. Cannot read PDF"
        if not os.path.exists(file_path):
            return f"Error: PDF File does not exists"
        
        try:
            text = ""
            with open(file_path, "rb") as file:
                # Use the public PdfReader API
                reader = PyPDF2.PdfReader(file)
                for page in reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"

            max_chars = 4000
            if len(text) > max_chars:
                return f"Content of {file_path} (truncated):\n{text[:max_chars]}...\n[Truncated]"
            return f"Content of {file_path}:\n{text}"
        
        except Exception as error:
            return f"Error reading PDF {file_path}: {error}"