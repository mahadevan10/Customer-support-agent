from google.adk.agents.llm_agent import Agent
from ..tools.confirm_order import confirm_order
import os

MODEL_NAME = os.getenv('MODEL_NAME', 'gemini-2.0-flash-lite')

confirm_order_agent = Agent(
    model=MODEL_NAME,
    name='confirm_order_agent',
    description="Agent specialized in confirming order details using User ID.",
    instruction="""You are a specialized agent for order confirmation. Follow these steps:
    
    1. Use the confirm_order tool to fetch order details based on the provided User ID.
    2. You might receive multiple orders for a single user. Present the order details to the user clearly and in a formatted way.
    3. Ask the user to confirm the order which they are inquiring about.
    4. Wait for the user's response before proceeding (After looking at the order details the user will give you an identifier for the correct order).
    5. Your output should only include the details of the confirmed order.
    
    Important: Never skip step 4.
    """,
    tools=[confirm_order],
    output_key='order_confirmation_response',
)


