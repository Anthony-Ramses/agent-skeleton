from pydantic import BaseModel, Field


class Task(BaseModel):
    name: str = Field(..., description="The name of the task")
    description: str = Field(..., description="A brief description of the task")
    difficulty: int = Field(..., description="The difficulty level of the task (1-5)")
    estimated_time: int = Field(
        ..., description="Estimated time to complete the task in minutes"
    )


class TaskResult(BaseModel):
    task: Task = Field(..., description="The task that was executed")
    success: bool = Field(
        ..., description="Whether the task was completed successfully"
    )
    output: str | None = Field(
        ..., description="The output or result of the task execution"
    )
