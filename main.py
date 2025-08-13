from agents.technical_agent import technical_agent
from agents.billing_agent import billing_agents
from agents.triage_agent import triage_agent

from context import UserContext
from agents.decorators import run


if __name__ == "__main__":
    print("📞 Welcome to the Console-Based Support Agent System")

    name = input("Enter your name: ")
    premium = input("Are you a premium user? (yes/no): ").lower().strip() == "yes"
    issue_type = input("What is your issue type? (billing/technical): ").lower().strip()

    user_context = UserContext(
        name=name,
        is_premium_user=premium,
        issue_type=issue_type
    )

    result = run(
        agent=triage_agent, 
        context=user_context
    )

    print("\n🤖 Response:")
    print(result)

    


