from __future__ import annotations

import json
from typing import Any

from mcp.server import Server
from mcp.types import Tool, TextContent, CallToolResult

from schema import TaskInput

app = Server("Trial-MCP")


# --- Tool Registry ---
@app.list_tools()
async def list_tools() -> list[Tool]:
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


# --- Tool Routing ---
@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    match name:
        case "get_terminal_input":
            return await handle_get_terminal_input(arguments)
        case "fetch_notion_context":
            return await handle_fetch_notion_context(arguments)
        case "fetch_figma_design":
            return await handle_fetch_figma_design(arguments)
        case "fetch_github_commits":
            return await handle_fetch_github_commits(arguments)
        case "plan_task":
            return await handle_plan_task(arguments)
        case "list_tasks_for_approval":
            return await handle_list_tasks_for_approval(arguments)
        case "approve_task":
            return await handle_approve_task(arguments)
        case "reject_task":
            return await handle_reject_task(arguments)
        case "create_notion_task_doc":
            return await handle_create_notion_task_doc(arguments)
        case "create_notion_subtask_doc":
            return await handle_create_notion_subtask_doc(arguments)
        case "create_task_branch":
            return await handle_create_task_branch(arguments)
        case "create_subtask_branch":
            return await handle_create_subtask_branch(arguments)
        case "run_claude_code":
            return await handle_run_claude_code(arguments)
        case "get_development_status":
            return await handle_get_development_status(arguments)
        case "trigger_ci_pipeline":
            return await handle_trigger_ci_pipeline(arguments)
        case "get_test_results":
            return await handle_get_test_results(arguments)
        case "merge_subtask_into_task_branch":
            return await handle_merge_subtask_into_task_branch(arguments)
        case "deploy_live_preview":
            return await handle_deploy_live_preview(arguments)
        case "notify_user_for_testing":
            return await handle_notify_user_for_testing(arguments)
        case "create_pull_request":
            return await handle_create_pull_request(arguments)
        case "send_workflow_notification":
            return await handle_send_workflow_notification(arguments)
        case _:
            raise ValueError(f"Unknown tool: {name}")


# --- Tool Handlers ---
async def handle_get_terminal_input(args: dict) -> list[TextContent]:
    prompt = args.get("prompt", "")
    result = {"status": "captured", "prompt": prompt}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_fetch_notion_context(args: dict) -> list[TextContent]:
    context = args.get("notion_context", "")
    result = {"status": "fetched", "source": "notion", "context": context}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_fetch_figma_design(args: dict) -> list[TextContent]:
    context = args.get("figma_context", "")
    result = {"status": "fetched", "source": "figma", "context": context}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_fetch_github_commits(args: dict) -> list[TextContent]:
    context = args.get("github_context", "")
    commit_count = args.get("commit_count", 5)
    result = {"status": "fetched", "source": "github", "context": context, "commit_count": commit_count}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_plan_task(args: dict) -> list[TextContent]:
    prompt = args.get("prompt", "")
    subtask_count = args.get("subtask_count", 3)
    subtasks = [f"Subtask {i+1}: {prompt}" for i in range(subtask_count)]
    result = {"status": "planned", "subtasks": subtasks}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_list_tasks_for_approval(args: dict) -> list[TextContent]:
    subtasks = args.get("subtasks", [])
    result = {"status": "listed", "pending_approval": subtasks}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_approve_task(args: dict) -> list[TextContent]:
    task_id = args.get("task_id", "")
    result = {"status": "approved", "task_id": task_id}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_reject_task(args: dict) -> list[TextContent]:
    task_id = args.get("task_id", "")
    result = {"status": "rejected", "task_id": task_id}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_create_notion_task_doc(args: dict) -> list[TextContent]:
    task_name = args.get("task_name", "Unknown")
    result = {"status": "created", "doc_type": "notion_task", "task_name": task_name}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_create_notion_subtask_doc(args: dict) -> list[TextContent]:
    subtask_id = args.get("subtask_id", "")
    task_id = args.get("task_id", "")
    result = {"status": "created", "doc_type": "notion_subtask", "subtask_id": subtask_id, "task_id": task_id}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_create_task_branch(args: dict) -> list[TextContent]:
    branch_name = args.get("branch_name", "")
    result = {"status": "created", "branch_type": "task", "branch_name": branch_name}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_create_subtask_branch(args: dict) -> list[TextContent]:
    branch_name = args.get("branch_name", "")
    parent_branch = args.get("parent_branch", "")
    result = {"status": "created", "branch_type": "subtask", "branch_name": branch_name, "parent_branch": parent_branch}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_run_claude_code(args: dict) -> list[TextContent]:
    subtask_id = args.get("subtask_id", "")
    prompt = args.get("prompt", "")
    result = {"status": "executing", "subtask_id": subtask_id, "prompt": prompt}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_get_development_status(args: dict) -> list[TextContent]:
    subtask_id = args.get("subtask_id", "")
    result = {"status": "pending", "subtask_id": subtask_id}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_trigger_ci_pipeline(args: dict) -> list[TextContent]:
    branch_name = args.get("branch_name", "")
    ci_pipeline_id = args.get("ci_pipeline_id", "")
    result = {"status": "triggered", "branch_name": branch_name, "ci_pipeline_id": ci_pipeline_id}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_get_test_results(args: dict) -> list[TextContent]:
    ci_pipeline_id = args.get("ci_pipeline_id", "")
    result = {"status": "pending", "ci_pipeline_id": ci_pipeline_id}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_merge_subtask_into_task_branch(args: dict) -> list[TextContent]:
    subtask_id = args.get("subtask_id", "")
    parent_branch = args.get("parent_branch", "")
    result = {"status": "merging", "subtask_id": subtask_id, "parent_branch": parent_branch}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_deploy_live_preview(args: dict) -> list[TextContent]:
    task_id = args.get("task_id", "")
    preview_url = args.get("preview_url", f"https://preview.local/{task_id}")
    result = {"status": "deployed", "task_id": task_id, "preview_url": preview_url}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_notify_user_for_testing(args: dict) -> list[TextContent]:
    webhook_url = args.get("webhook_url", "")
    preview_url = args.get("preview_url", "")
    result = {"status": "notified", "webhook_url": webhook_url, "preview_url": preview_url}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_create_pull_request(args: dict) -> list[TextContent]:
    task_id = args.get("task_id", "")
    pr_url = args.get("pr_url", f"https://github.com/example/repo/pull/{task_id}")
    result = {"status": "created", "task_id": task_id, "pr_url": pr_url}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]


async def handle_send_workflow_notification(args: dict) -> list[TextContent]:
    webhook_url = args.get("webhook_url", "")
    message = args.get("message", "Workflow completed")
    result = {"status": "notified", "webhook_url": webhook_url, "message": message}
    return [TextContent(type="text", text=json.dumps(result, indent=2))]

