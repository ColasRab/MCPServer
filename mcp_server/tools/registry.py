"""Tool registry and definitions for the MCP server."""

from mcp.types import Tool


def get_tool_registry() -> list[Tool]:
    """Return the complete list of available tools."""
    return [
        Tool(
            name="get_terminal_input",
            description="Capture user prompt and task description from terminal.",
            inputSchema={
                "type": "object",
                "properties": {
                    "prompt": {"type": "string", "description": "The user's raw task description"}
                },
                "required": ["prompt"]
            }
        ),
        Tool(
            name="fetch_notion_context",
            description="Pull specs, docs, and existing context from Notion.",
            inputSchema={
                "type": "object",
                "properties": {
                    "notion_context": {"type": "string", "description": "Context fetched from Notion"}
                },
                "required": ["notion_context"]
            }
        ),
        Tool(
            name="fetch_figma_design",
            description="Retrieve Figma design files and components.",
            inputSchema={
                "type": "object",
                "properties": {
                    "figma_context": {"type": "string", "description": "Context fetched from Figma"}
                },
                "required": ["figma_context"]
            }
        ),
        Tool(
            name="fetch_github_commits",
            description="Get recent codebase commits for context.",
            inputSchema={
                "type": "object",
                "properties": {
                    "github_context": {"type": "string", "description": "Context fetched from GitHub"},
                    "commit_count": {"type": "integer", "description": "Number of commits to fetch", "default": 5}
                },
                "required": ["github_context"]
            }
        ),
        Tool(
            name="plan_task",
            description="Send input to Claude, get back N subtasks.",
            inputSchema={
                "type": "object",
                "properties": {
                    "prompt": {"type": "string", "description": "The task to plan"},
                    "subtask_count": {"type": "integer", "description": "Number of subtasks to generate", "default": 3}
                },
                "required": ["prompt"]
            }
        ),
        Tool(
            name="list_tasks_for_approval",
            description="Present tasks to user in terminal and wait for confirmation.",
            inputSchema={
                "type": "object",
                "properties": {
                    "subtasks": {"type": "array", "items": {"type": "string"}, "description": "List of subtasks for approval"}
                },
                "required": ["subtasks"]
            }
        ),
        Tool(
            name="approve_task",
            description="Approve a task or subtask.",
            inputSchema={
                "type": "object",
                "properties": {
                    "task_id": {"type": "string", "description": "Task identifier"}
                },
                "required": ["task_id"]
            }
        ),
        Tool(
            name="reject_task",
            description="Reject a task or subtask.",
            inputSchema={
                "type": "object",
                "properties": {
                    "task_id": {"type": "string", "description": "Task identifier"}
                },
                "required": ["task_id"]
            }
        ),
        Tool(
            name="create_notion_task_doc",
            description="Create parent task document in Notion.",
            inputSchema={
                "type": "object",
                "properties": {
                    "task_name": {"type": "string", "description": "Name of the task"},
                    "task_id": {"type": "string", "description": "Task identifier"}
                },
                "required": ["task_name"]
            }
        ),
        Tool(
            name="create_notion_subtask_doc",
            description="Create individual subtask documents in Notion.",
            inputSchema={
                "type": "object",
                "properties": {
                    "subtask_id": {"type": "string", "description": "Subtask identifier"},
                    "task_id": {"type": "string", "description": "Parent task identifier"}
                },
                "required": ["subtask_id", "task_id"]
            }
        ),
        Tool(
            name="create_task_branch",
            description="Create parent task branch in GitHub.",
            inputSchema={
                "type": "object",
                "properties": {
                    "branch_name": {"type": "string", "description": "Branch name"},
                    "task_name": {"type": "string", "description": "Task name"}
                },
                "required": ["branch_name"]
            }
        ),
        Tool(
            name="create_subtask_branch",
            description="Create branch per subtask.",
            inputSchema={
                "type": "object",
                "properties": {
                    "branch_name": {"type": "string", "description": "Branch name"},
                    "parent_branch": {"type": "string", "description": "Parent branch name"},
                    "subtask_id": {"type": "string", "description": "Subtask identifier"}
                },
                "required": ["branch_name", "parent_branch"]
            }
        ),
        Tool(
            name="run_claude_code",
            description="Invoke Claude to develop each subtask.",
            inputSchema={
                "type": "object",
                "properties": {
                    "subtask_id": {"type": "string", "description": "Subtask identifier"},
                    "prompt": {"type": "string", "description": "Development task prompt"}
                },
                "required": ["subtask_id", "prompt"]
            }
        ),
        Tool(
            name="get_development_status",
            description="Poll or check if development is complete.",
            inputSchema={
                "type": "object",
                "properties": {
                    "subtask_id": {"type": "string", "description": "Subtask identifier"}
                },
                "required": ["subtask_id"]
            }
        ),
        Tool(
            name="trigger_ci_pipeline",
            description="Trigger CI/CD pipeline per subtask branch.",
            inputSchema={
                "type": "object",
                "properties": {
                    "ci_pipeline_id": {"type": "string", "description": "CI pipeline identifier"},
                    "branch_name": {"type": "string", "description": "Branch to test"}
                },
                "required": ["branch_name"]
            }
        ),
        Tool(
            name="get_test_results",
            description="Fetch pass/fail results from CI/CD.",
            inputSchema={
                "type": "object",
                "properties": {
                    "ci_pipeline_id": {"type": "string", "description": "CI pipeline identifier"}
                },
                "required": ["ci_pipeline_id"]
            }
        ),
        Tool(
            name="merge_subtask_into_task_branch",
            description="Merge each subtask branch into parent task branch.",
            inputSchema={
                "type": "object",
                "properties": {
                    "subtask_id": {"type": "string", "description": "Subtask identifier"},
                    "parent_branch": {"type": "string", "description": "Parent branch name"}
                },
                "required": ["subtask_id", "parent_branch"]
            }
        ),
        Tool(
            name="deploy_live_preview",
            description="Spin up a live product preview environment.",
            inputSchema={
                "type": "object",
                "properties": {
                    "task_id": {"type": "string", "description": "Task identifier"},
                    "preview_url": {"type": "string", "description": "Optional preview URL"}
                },
                "required": ["task_id"]
            }
        ),
        Tool(
            name="notify_user_for_testing",
            description="Notify user that preview is ready.",
            inputSchema={
                "type": "object",
                "properties": {
                    "webhook_url": {"type": "string", "description": "Webhook endpoint for notification"},
                    "preview_url": {"type": "string", "description": "Preview URL to share"}
                },
                "required": ["webhook_url"]
            }
        ),
        Tool(
            name="create_pull_request",
            description="Open PR from task branch to main.",
            inputSchema={
                "type": "object",
                "properties": {
                    "task_id": {"type": "string", "description": "Task identifier"},
                    "pr_url": {"type": "string", "description": "Optional PR URL"}
                },
                "required": ["task_id"]
            }
        ),
        Tool(
            name="send_workflow_notification",
            description="Send final notification via webhook.",
            inputSchema={
                "type": "object",
                "properties": {
                    "webhook_url": {"type": "string", "description": "Webhook endpoint"},
                    "message": {"type": "string", "description": "Notification message"}
                },
                "required": ["webhook_url"]
            }
        )
    ]
