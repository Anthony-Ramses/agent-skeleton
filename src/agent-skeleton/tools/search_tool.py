from tools.base_tool import Tool


class SearchTool(Tool):
    def run(self, input: str) -> str:
        return f"[SearchTool] Searching for: {input}"
