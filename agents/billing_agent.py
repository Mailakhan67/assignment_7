from agents.decorators import agent
from tools.billing_tools import process_refund

@agent(tools=[process_refund])
def billing_agents():
    """Handles all billing-related queries."""
