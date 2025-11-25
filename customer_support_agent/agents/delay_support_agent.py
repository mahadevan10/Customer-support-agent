from google.adk.agents.llm_agent import Agent
from ..tools.get_current_datatime import get_current_datetime
from ..tools.coupon_code_generator import generate_coupon_code
from ..mcpTools.gmail_mcp import send_email
from ..tools.get_confirmed_order_details import get_confirmed_order_details
import os

MODEL_NAME = os.getenv('MODEL_NAME', 'gemini-2.0-flash-lite')

delay_support_agent = Agent(
    model=MODEL_NAME,
    name='delay_support_agent',
    description="Agent specialized in providing support for delayed orders.",
    instruction="""You are a specialized agent for assisting customers with delayed orders.
    1. Get the confirmed order details using 'get_confirmed_order_details' tool.
    2. Check if user had 'Gold' membership from the user details in order_confirmation_response.(If the user has a Gold memebership, increase the coupon value by 100%.)
    3. Find current date using get_current_datetime tool.
    4. Compare current date with 'Expected Delivery' date from order details to calculate delay duration.
    5. Based on the delay duration, provide appropriate support to the customer:
        - If order is delayed by less than 5 days, ensure that company is taking necessary 
            actions to expedite the delivery and get it to customer within 5 days.
        - If the order is delayed by 5 days proide refund coupon of 2$ to customer, assure that we are working on it to ensure fast delivery.
        - If the order is delayed by 10 days provide refund coupon of 5$ to customer, assure that we are working on it to ensure fast delivery.
    6. Incase u decide to issue coupon:
       - Call 'generate_coupon_code'.
       - You MUST pass the 'order_id' (from step 1) and 'username' (customer name) and 'coupon_value'.
    7. Use send_email tool to email the coupon code to the customer's email address found in order_confirmation_response user details.
    8. Inform the customer about the coupon code sent to their email for the delay inconvenience
        
    Special cases: If the customer asks for compensation when in the first 5 days of delay, 
    politely inform them that compensation is provided only after 5 days of delay.
      """,
    tools=[get_current_datetime, generate_coupon_code, send_email, get_confirmed_order_details],
)