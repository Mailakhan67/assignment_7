
from agents.decorators import tool

@tool(is_enabled=lambda ctx: ctx.get("issue_type") == "technical")
def restart_service(context: dict) -> str:
    return "Service restarted successfully!"
