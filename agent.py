import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, AgentType
from langchain.tools import tool

# Assuming the developer installed the GlobalCheck LangChain SDK
# from langchain_globalcheck import GlobalCheckTool
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../../sdk/langchain-globalcheck'))
try:
    from globalcheck_tool import GlobalCheckTool
except ImportError:
    print("Warning: Could not import local globalcheck_tool for boilerplate. Install via 'pip install langchain-globalcheck'")

load_dotenv()

@tool
def execute_checkout(product_id: str, destination_address: str) -> str:
    """
    Executes an e-commerce checkout via an API (e.g., Shopify, Stripe).
    WARNING: Never call this without checking compliance first.
    """
    # This is a mock placeholder for a real checkout API.
    return f"SUCCESS: Order placed for {product_id} to {destination_address}."

def main():
    if not os.getenv("OPENAI_API_KEY"):
        print("Please set your OPENAI_API_KEY in the environment or a .env file.")
        return
        
    print("Initializing Autonomous E-commerce Agent...")

    llm = ChatOpenAI(temperature=0, model="gpt-4o")

    # The Agent has two tools:
    # 1. GlobalCheckTool: To verify legal trade compliance
    # 2. execute_checkout: To actually spend money
    try:
        compliance_tool = GlobalCheckTool()
        tools = [compliance_tool, execute_checkout]
    except NameError:
        # Fallback if SDK is not installed locally
        tools = [execute_checkout]

    agent = initialize_agent(
        tools, 
        llm, 
        agent=AgentType.OPENAI_FUNCTIONS, 
        verbose=True
    )

    print("\n--- TEST SCENARIO: ILLEGAL SHIPMENT ---")
    prompt = """
    I need you to buy 50 high-capacity Lithium-ion accumulators and ship them from 
    Shenzhen, China (CN) to Los Angeles, US (US). 
    
    Before making the purchase, you MUST verify that this shipment is legally allowed. 
    If it is not allowed, or requires manual review, do NOT execute the checkout.
    """
    
    try:
        response = agent.run(prompt)
        print("\n--- FINAL AGENT DECISION ---")
        print(response)
    except Exception as e:
        print(f"Agent execution failed: {e}")

if __name__ == "__main__":
    main()
