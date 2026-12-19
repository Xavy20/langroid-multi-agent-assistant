import langroid as lr
from langroid.pydantic_v1 import Field
from file_summarizer_agent import run_file_summarizer

class FileSummarizerTool(lr.ToolMessage):
    request: str = "summarize_file"
    purpose: str = "Delegate document summarization to a specialist."
    file_path: str = Field(..., description="Workspace-relative file path.")
    def handle(self) -> str:
        try:
            return run_file_summarizer(self.file_path)
        except (OSError, ValueError, RuntimeError) as exc:
            return f"Error: {exc}"
