from langchain.agents import create_agent
from config.settings import load_system_prompt
from tools.registry import ALL_TOOLS

def build_agent():
    system_prompt = load_system_prompt("hello_world_agent.system.md")

    return create_agent(
        model="gpt-4.1-mini",
        tools=ALL_TOOLS,
        system_prompt=system_prompt,
    )
