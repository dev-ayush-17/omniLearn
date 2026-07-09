from .registry import registry
from .calculator import CalculatorTool
from .datetime_tool import DateTimeTool
from .file_reader import FileReaderTool
from .pdf_tool import PDFTool 
from .summariser import SummarizerTool
from .rag_tool import RAGTool

calculator_tool = CalculatorTool()
datetime_tool = DateTimeTool()
file_reader_tool = FileReaderTool()
summarizer_tool = SummarizerTool()
pdf_tool = PDFTool()
rag_tool = RAGTool()


registry.register(calculator_tool)
registry.register(datetime_tool)
registry.register(file_reader_tool)
registry.register(summarizer_tool)
registry.register(pdf_tool)
registry.register(rag_tool)


__all__ = ["registry"]
