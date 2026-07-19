from tools.base_tool import Tool


class BaseAgent:
    def __init__(self, name: str, tools: list[Tool], system_prompt: str):
        self.name = name
        self.tools = tools
        self.system_prompt = system_prompt
        self.memory: list = []

    def __repr__(self):
        return f"BaseAgent(name='{self.name}', tools={self.tools})"

    def think(self, task: str) -> str:
        self.memory.append({"role": "user", "content": task})
        # (LLM call will go here)
        return f"Agent {self.name} is thinking about: {task}"

    def get_tool(self, name: str) -> Tool | None:
        return next((t for t in self.tools if t.name == name), None)
