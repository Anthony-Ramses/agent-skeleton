from openai import AsyncOpenAI
from utils.config import config
from models.task import Task, TaskResult


class LLMClient:
    def __init__(self, api_key: str = config.api_key, model: str = config.model_name):
        self.api_key = api_key
        self.model = model

    async def generate_response(self, prompt: str) -> str:
        client = AsyncOpenAI(api_key=self.api_key, base_url=config.base_url)
        response = await client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt},
            ],
            max_tokens=config.max_tokens,
            temperature=config.temperature,
            response_format=TaskResult.model_json_schema(),
        )
        return response.choices[0].message.content

    async def execute_task(self, task: Task) -> TaskResult:
        prompt = f"Task: {task.name}\nDescription: {task.description}\nDifficulty: {task.difficulty}\nEstimated Time: {task.estimated_time} minutes\nPlease provide a detailed response."
        response = await self.generate_response(prompt)
        return TaskResult(task=task, success=True, output=response)
