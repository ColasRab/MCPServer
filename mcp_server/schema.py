from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


class TaskInput(BaseModel):
    prompt: str = Field(default="", description="The user's raw task description or terminal input.")
    notion_context: str = Field(default="", description="Context fetched from Notion.")
    figma_context: str = Field(default="", description="Context fetched from Figma.")
    github_context: str = Field(default="", description="Context fetched from GitHub.")
    task_name: str = Field(default="", description="The task or project name.")
    task_id: str = Field(default="", description="Identifier for the parent task.")
    subtask_id: str = Field(default="", description="Identifier for a specific subtask.")
    branch_name: str = Field(default="", description="The branch name to create or merge into.")
    parent_branch: str = Field(default="", description="The parent branch for a subtask branch.")
    preview_url: str = Field(default="", description="Live preview URL.")
    pr_url: str = Field(default="", description="Pull request URL.")
    ci_pipeline_id: str = Field(default="", description="CI pipeline identifier.")
    webhook_url: str = Field(default="", description="Webhook endpoint for notifications.")
    commit_count: int = Field(default=5, ge=0, description="How many recent commits to inspect.")
    subtask_count: int = Field(default=0, ge=0, description="Number of subtasks to generate.")
    subtasks: list[str] = Field(default_factory=list, description="Planned or approved subtasks.")
    metadata: dict[str, Any] = Field(default_factory=dict, description="Additional tool-specific metadata.")
