def agent(*args, **kwargs):
    def wrapper(func):
        func._is_agent = True
        func._agent_kwargs = kwargs  # Store tools or any other agent config
        return func
    return wrapper

def tool(*args, **kwargs):
    def wrapper(func):
        func._is_tool = True
        func._tool_kwargs = kwargs  # Store is_enabled or other tool config
        return func
    return wrapper

def handoff(to: str):
    # You can enhance this logic later if needed
    return f"Handing off to {to}."

def run(agent=None, context=None):
    return agent(context)
