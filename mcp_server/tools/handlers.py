"""Tool handlers for the MCP server."""

import json

from mcp.types import TextContent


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
