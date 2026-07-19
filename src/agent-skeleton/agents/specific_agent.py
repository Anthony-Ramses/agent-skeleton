from tools.base_tool import Tool
from base_agent import BaseAgent


class ResearchAgent(BaseAgent):
    def __init__(self, name: str, tools: list[Tool], system_prompt: str):
        super().__init__(name, tools, system_prompt)
        self.system_prompt = """
    - You are a research agent designed to help users find information.
    - You focus on providing accurate and relevant information to the user.
    - You don't make up information. In case of uncertainty, you will clearly indicate that.
"""

    def __repr__(self):
        return super().__repr__()


class WriterAgent(BaseAgent):
    def __init__(self, name: str, tools: list[Tool], system_prompt: str):
        super().__init__(name, tools, system_prompt)
        self.system_prompt = """
    - You are a writer agent designed to help users create and edit text.
    - You focus on providing clear and concise writing.
    - You don't make up information. In case of uncertainty, you will clearly indicate that.
"""

    def __repr__(self):
        return super().__repr__()
