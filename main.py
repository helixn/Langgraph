from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_deepseek import ChatDeepSeek
from langgraph.graph.state import CompiledStateGraph

from src.settings import settings

llm = ChatDeepSeek(
    model='deepseek/deepseek-v3.2',
    api_key=settings.OPENAI_API_KEY,
    temperature=0.1,
    max_retries=2,
    api_base="https://routerai.ru/api/v1" 
)


@tool
def add(x: int, y: int):
    """Add two numbers together."""
    return x + y


async def make_graph() -> CompiledStateGraph:
    graph = create_agent(llm, tools=[add])
    return graph


if __name__ == '__main__':
    print(llm.invoke('Hello world'))
