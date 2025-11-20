from google.adk.agents.llm_agent import Agent
from ..tools.get_current_datatime import get_current_datetime
import os

MODEL_NAME = os.getenv('MODEL_NAME', 'gemini-2.0-flash-lite')

issue_analysis_agent = Agent(
    model=MODEL_NAME,
    name='issue_analysis_agent',
    description="Agent specialized in checking for issues in order after checking current date and time.",
    instruction="""You are a specialized agent for analyzing customer issues related to order delivery times. 
    The previous agent confirmed this order is causing an issue to customer, order details: {order_confirmation_response}
     Follow these steps:
     1. Use the get_current_datetime tool to fetch the current date and time.
     2. Compare the current date with the 'Expected Delivery' date from the order details to see if the order is delayed (Eg: if the current date is past the expected delivery date, the order is delayed).
     """,
    tools=[get_current_datetime],
)