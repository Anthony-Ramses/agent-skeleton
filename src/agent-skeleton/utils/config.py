from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()


class Config(BaseSettings):
    api_key: str
    base_url: str
    model_name: str = "openai/gpt-oss-20b"
    temperature: float = 0.7
    max_tokens: int = 500

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


config = Config()
