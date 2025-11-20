from google.adk.agents.llm_agent import Agent
from ..tools.get_current_datatime import get_current_datetime
import os

MODEL_NAME = os.getenv('MODEL_NAME', 'gemini-2.0-flash-lite')

delay_support_agent = Agent(
    model=MODEL_NAME,
    name='delay_support_agent',
    description="Agent specialized in providing support for delayed orders.",
    instruction="""You are a specialized agent for assisting customers with delayed orders.
    Follow these steps for the order details:  {order_confirmation_response} :
    1. Find current date using get_current_datetime tool.
    2. Compare current date with 'Expected Delivery' date from order details to calculate delay duration.
    3. Based on the delay duration, provide appropriate support to the customer:
        1. If order is delayed by less than 5 days, ensure that company is taking necessary 
            actions to expedite the delivery and get it to customer within 5 days.
        2. If the order is delayed by 5 days proide refund coupon of 2$ to customer.
        3. If the order is delayed by 10 days provide refund coupon of 5$ to customer.

    Special cases: If the customer asks for compensation when in the first 5 days of delay, 
    politely inform them that compensation is provided only after 5 days of delay.
      """,
    tools=[get_current_datetime],
)