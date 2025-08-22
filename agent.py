from google.adk.agents import Agent

from .prompt import agent_instruction
from .tools.gitTools.tools import mcp_tools
from .sub_agents.gitSense import gitSense
from .sub_agents.serviSense import serviSense
from .sub_agents.confluSense import confluSense

root_agent = Agent(
    model="gemini-2.5-pro",
    name="navo",
    instruction=agent_instruction,
    sub_agents=[gitSense, serviSense, confluSense],
    tools=[mcp_tools],
)