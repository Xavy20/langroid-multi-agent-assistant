import langroid as lr
from langroid.pydantic_v1 import Field
from file_search_agent import run_file_search

class FileSearchTool(lr.ToolMessage):
    request: str = "file_search"
    purpose: str = "Delegate document search to a specialist."
    directory: str = Field(..., description="Workspace-relative directory.")
    query: str = Field(..., description="Search topic.")
    def handle(self) -> str:
        try:
            return run_file_search(self.directory, self.query)
        except (OSError, ValueError, RuntimeError) as exc:
            return f"Error: {exc}"
