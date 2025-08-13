
from agents.decorators import tool


@tool(is_enabled = lambda ctx: ctx.get("is_permium_user") == True)

def process_refund(context:dict) -> str:
    name = context.get("name" , "Customer")
    return f"Refund processed successfully for premium user {name}."