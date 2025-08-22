from google.adk.agents import Agent

from .prompt import agent_instruction

agent = Agent(
    model="gemini-2.5-pro",
    name="confluSense",
    instruction=agent_instruction,
)