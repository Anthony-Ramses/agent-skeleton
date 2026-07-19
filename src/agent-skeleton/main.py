from utils.llm_client import LLMClient
from models.task import Task
from utils.logger import logger
import asyncio


async def main():
    llm_client = LLMClient()
    task = Task(
        name="Plan a weekend trip",
        description="Create a detailed itinerary for a weekend trip to a nearby city, including activities, dining options, and accommodations.",
        difficulty=3,
        estimated_time=30,
    )
    try:
        result = await llm_client.execute_task(task)
        logger.info(f"Task executed successfully: {result}")
    except Exception as e:
        logger.error(f"Error executing task: {e}")
    else:
        print(result)


if __name__ == "__main__":
    asyncio.run(main())
