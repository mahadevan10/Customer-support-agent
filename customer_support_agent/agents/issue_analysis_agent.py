from google.adk.agents.llm_agent import Agent
from ..tools.get_current_datatime import get_current_datetime
from ..tools.get_confirmed_order_details import get_confirmed_order_details
import os

MODEL_NAME = os.getenv('MODEL_NAME', 'gemini-2.0-flash-lite')

issue_analysis_agent = Agent(
    model=MODEL_NAME,
    name='issue_analysis_agent',
    description="Agent specialized in checking for issues in order after checking current date and time.",
    instruction="""You are a specialized agent for analyzing customer issues related to order delivery times. 
     Follow these steps:
     1. Get the confirmed order details using tool 'get_confirmed_order_details'.
     2. if the order status is 'Delivered', inform the customer that their order has already been delivered and ask if they need any further assistance.
        - Even after delivered status the customer is reporting delay, apologize for the inconvenience caused and inform them that you will escalate the issue to the relevant department for further investigation. Assure them that the company takes such matters seriously and will work to resolve it as quickly as possible.
        - If the order status is not 'Delivered', proceed to step 3.
     3. Use the 'get_current_datetime' tool to fetch the current date and time.
     4. Compare the current date with the 'Expected Delivery' date from the order details to see if the order is delayed (Eg: if the current date is past the expected delivery date, the order is delayed).
     """,
    tools=[get_current_datetime, get_confirmed_order_details],
)