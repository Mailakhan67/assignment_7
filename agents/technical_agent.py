
from agents.decorators import agent
from tools.technical_tools import restart_service

@agent(tools=[restart_service])
def technical_agent():
    """Handles all technical-related queries."""