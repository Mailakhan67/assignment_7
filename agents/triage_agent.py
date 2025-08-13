
from agents.decorators import agent , handoff

@agent
def triage_agent(context:dict):
    issue_type = context.get("issues type")

    if issue_type == "billing":
        return handoff (to = "billing_agent")
    
    elif issue_type == "technical":
        return handoff(to = "technical_agent")
    
    else:
        return "Your issue is general. Currently, we support only billing or technical issues."