"""Main MCP server instance and routing."""

from mcp.server.fastmcp import FastMCP
from mcp.types import TextContent

from .tools.registry import get_tool_registry
from .tools.handlers import (
    handle_get_terminal_input,
    handle_fetch_notion_context,
    handle_fetch_figma_design,
    handle_fetch_github_commits,
    handle_plan_task,
    handle_list_tasks_for_approval,
    handle_approve_task,
    handle_reject_task,
    handle_create_notion_task_doc,
    handle_create_notion_subtask_doc,
    handle_create_task_branch,
    handle_create_subtask_branch,
    handle_run_claude_code,
    handle_get_development_status,
    handle_trigger_ci_pipeline,
    handle_get_test_results,
    handle_merge_subtask_into_task_branch,
    handle_deploy_live_preview,
    handle_notify_user_for_testing,
    handle_create_pull_request,
    handle_send_workflow_notification,
)

# Initialize server
app = FastMCP("Trial-MCP")


# --- Tool Registry ---
# Tools are automatically registered via decorators
@app.tool()
async def get_terminal_input(prompt: str) -> str:
    """Capture user prompt and task description from terminal."""
    return (await handle_get_terminal_input({"prompt": prompt}))[0].text


@app.tool()
async def fetch_notion_context(notion_context: str) -> str:
    """Pull specs, docs, and existing context from Notion."""
    return (await handle_fetch_notion_context({"notion_context": notion_context}))[0].text


@app.tool()
async def fetch_figma_design(figma_context: str) -> str:
    """Retrieve Figma design files and components."""
    return (await handle_fetch_figma_design({"figma_context": figma_context}))[0].text


@app.tool()
async def fetch_github_commits(github_context: str, commit_count: int = 5) -> str:
    """Get recent codebase commits for context."""
    return (await handle_fetch_github_commits({"github_context": github_context, "commit_count": commit_count}))[0].text


@app.tool()
async def plan_task(prompt: str, subtask_count: int = 3) -> str:
    """Send input to Claude, get back N subtasks."""
    return (await handle_plan_task({"prompt": prompt, "subtask_count": subtask_count}))[0].text


@app.tool()
async def list_tasks_for_approval(subtasks: list[str]) -> str:
    """Present tasks to user in terminal and wait for confirmation."""
    return (await handle_list_tasks_for_approval({"subtasks": subtasks}))[0].text


@app.tool()
async def approve_task(task_id: str) -> str:
    """Approve a task or subtask."""
    return (await handle_approve_task({"task_id": task_id}))[0].text


@app.tool()
async def reject_task(task_id: str) -> str:
    """Reject a task or subtask."""
    return (await handle_reject_task({"task_id": task_id}))[0].text


@app.tool()
async def create_notion_task_doc(task_name: str, task_id: str = "") -> str:
    """Create parent task document in Notion."""
    return (await handle_create_notion_task_doc({"task_name": task_name}))[0].text


@app.tool()
async def create_notion_subtask_doc(subtask_id: str, task_id: str) -> str:
    """Create individual subtask documents in Notion."""
    return (await handle_create_notion_subtask_doc({"subtask_id": subtask_id, "task_id": task_id}))[0].text


@app.tool()
async def create_task_branch(branch_name: str, task_name: str = "") -> str:
    """Create parent task branch in GitHub."""
    return (await handle_create_task_branch({"branch_name": branch_name}))[0].text


@app.tool()
async def create_subtask_branch(branch_name: str, parent_branch: str, subtask_id: str = "") -> str:
    """Create branch per subtask."""
    return (await handle_create_subtask_branch({"branch_name": branch_name, "parent_branch": parent_branch}))[0].text


@app.tool()
async def run_claude_code(subtask_id: str, prompt: str) -> str:
    """Invoke Claude to develop each subtask."""
    return (await handle_run_claude_code({"subtask_id": subtask_id, "prompt": prompt}))[0].text


@app.tool()
async def get_development_status(subtask_id: str) -> str:
    """Poll or check if development is complete."""
    return (await handle_get_development_status({"subtask_id": subtask_id}))[0].text


@app.tool()
async def trigger_ci_pipeline(branch_name: str, ci_pipeline_id: str = "") -> str:
    """Trigger CI/CD pipeline per subtask branch."""
    return (await handle_trigger_ci_pipeline({"branch_name": branch_name, "ci_pipeline_id": ci_pipeline_id}))[0].text


@app.tool()
async def get_test_results(ci_pipeline_id: str) -> str:
    """Fetch pass/fail results from CI/CD."""
    return (await handle_get_test_results({"ci_pipeline_id": ci_pipeline_id}))[0].text


@app.tool()
async def merge_subtask_into_task_branch(subtask_id: str, parent_branch: str) -> str:
    """Merge each subtask branch into parent task branch."""
    return (await handle_merge_subtask_into_task_branch({"subtask_id": subtask_id, "parent_branch": parent_branch}))[0].text


@app.tool()
async def deploy_live_preview(task_id: str, preview_url: str = "") -> str:
    """Spin up a live product preview environment."""
    return (await handle_deploy_live_preview({"task_id": task_id, "preview_url": preview_url}))[0].text


@app.tool()
async def notify_user_for_testing(webhook_url: str, preview_url: str = "") -> str:
    """Notify user that preview is ready."""
    return (await handle_notify_user_for_testing({"webhook_url": webhook_url, "preview_url": preview_url}))[0].text


@app.tool()
async def create_pull_request(task_id: str, pr_url: str = "") -> str:
    """Open PR from task branch to main."""
    return (await handle_create_pull_request({"task_id": task_id, "pr_url": pr_url}))[0].text


@app.tool()
async def send_workflow_notification(webhook_url: str, message: str = "Workflow completed") -> str:
    """Send final notification via webhook."""
    return (await handle_send_workflow_notification({"webhook_url": webhook_url, "message": message}))[0].text
