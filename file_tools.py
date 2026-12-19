import os
from pathlib import Path
import langroid as lr
from langroid.pydantic_v1 import Field

def workspace_path(path: str) -> Path:
    root = Path(os.getenv("FILE_ASSISTANT_WORKSPACE", "workspace")).resolve()
    target = (root / path).resolve()
    if not target.is_relative_to(root):
        raise ValueError("Path must remain inside the workspace.")
    return target

class ListDirTool(lr.ToolMessage):
    request: str = "list_dir"
    purpose: str = "List workspace directory contents."
    path: str = Field(..., description="Workspace-relative directory.")
    def handle(self) -> str:
        try:
            return "\n".join(sorted(p.name for p in workspace_path(self.path).iterdir()))
        except (OSError, ValueError, RuntimeError) as exc:
            return f"Error: {exc}"

class ReadFileTool(lr.ToolMessage):
    request: str = "read_file"
    purpose: str = "Read a UTF-8 workspace document."
    path: str = Field(..., description="Workspace-relative file.")
    def handle(self) -> str:
        try:
            return workspace_path(self.path).read_text(encoding="utf-8")
        except (OSError, ValueError, RuntimeError) as exc:
            return f"Error: {exc}"

class WriteFileTool(lr.ToolMessage):
    request: str = "write_file"
    purpose: str = "Create a new workspace file without overwriting."
    path: str = Field(..., description="Workspace-relative new file.")
    content: str = Field(..., description="Report text.")
    def handle(self) -> str:
        try:
            with workspace_path(self.path).open("x", encoding="utf-8") as f:
                f.write(self.content)
            return f"Successfully wrote to {self.path}"
        except (OSError, ValueError, RuntimeError) as exc:
            return f"Error: {exc}"
