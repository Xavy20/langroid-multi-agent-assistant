from unittest.mock import patch, Mock
import pytest
from file_tools import ListDirTool, ReadFileTool, WriteFileTool
from search_tool import FileSearchTool
from summarizer_tool import FileSummarizerTool
from multi_agent_assistant import run_multi_agent_assistant

@pytest.fixture
def workspace(tmp_path, monkeypatch):
    monkeypatch.setenv("FILE_ASSISTANT_WORKSPACE", str(tmp_path))
    (tmp_path / "music.md").write_text("Jazz piano", encoding="utf-8")
    return tmp_path

def test_read_list(workspace):
    assert ListDirTool(path=".").handle() == "music.md"
    assert ReadFileTool(path="music.md").handle() == "Jazz piano"

def test_report_creation(workspace):
    assert WriteFileTool(path="report.md", content="# Summary").handle().startswith("Successfully")
    assert (workspace / "report.md").read_text() == "# Summary"
    assert WriteFileTool(path="report.md", content="Changed").handle().startswith("Error:")

def test_path_containment(workspace):
    assert ReadFileTool(path="../outside.txt").handle().startswith("Error:")
    assert WriteFileTool(path="../outside.txt", content="test").handle().startswith("Error:")

@patch("search_tool.run_file_search", return_value="music.md")
def test_search_delegation(search):
    assert FileSearchTool(directory=".", query="music").handle() == "music.md"
    search.assert_called_once_with(".", "music")

@patch("summarizer_tool.run_file_summarizer", return_value="Jazz overview")
def test_summary_delegation(summary):
    assert FileSummarizerTool(file_path="music.md").handle() == "Jazz overview"
    summary.assert_called_once_with("music.md")

@patch("multi_agent_assistant.MultiAgentFileAssistantConfig")
@patch("multi_agent_assistant.lr.Task")
@patch("multi_agent_assistant.lr.ChatAgent")
def test_orchestration(agent, task, config):
    task.return_value.run.return_value = Mock(content="Report ready")
    assert run_multi_agent_assistant("Summarize music") == "Report ready"
    assert agent.return_value.enable_message.call_count == 6
    task.return_value.run.assert_called_once_with("Summarize music")
