from google.adk.agents import Agent

from .prompt import agent_instruction
from tools.gitTools.tools import mcp_tools

agent = Agent(
    model="gemini-2.5-pro",
    name="gitSense",
    instruction=agent_instruction,
    tools=[mcp_tools],
)