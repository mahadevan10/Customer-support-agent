from google.adk.runners import Runner
from google.adk.agents.llm_agent import Agent
from google.adk.tools import AgentTool
from .agents.confirm_order_agent import confirm_order_agent
from .agents.issue_analysis_agent import issue_analysis_agent
from .agents.delay_support_agent import delay_support_agent
import dotenv
import os

dotenv.load_dotenv()

# Wrap the sub-agent as a tool
confirm_order_tool = AgentTool(agent=confirm_order_agent)
issue_analysis_tool = AgentTool(agent=issue_analysis_agent)
delay_support_tool = AgentTool(agent=delay_support_agent)  

MODEL_NAME = os.getenv('MODEL_NAME', 'gemini-2.0-flash-lite')

root_agent = Agent(
    model=MODEL_NAME,
    name='root_agent',
    description="""You are a helpful and professional customer support agent for an e-commerce platform.
    You assist customers with their inquiries, provide product information, and help resolve issues.""",
    instruction="""You have follow these steps to assist the customer:
    1. Greet the customer politely.
    2. Understand the customer's inquiry or issue.
    3. Paraphrase the customer's concern to confirm understanding.
    4. Use the confirm_order_agent to fetch order details.
    5. Use the issue_analysis_agent to analyze if there are any issues with the confirmed order.
    6. If there is an issue with order:
        - Apologize to the customer for the inconvenience.
        - If the issue is a delay, use delay_support_tool.
    
    Rules to follow:
    - Always maintain a polite and professional tone.
    - Ensure to confirm the customer's concern by paraphrasing it before proceeding. (Eg: user: "where is my order?" agent: "You would like to know the status of your order, correct?")
    - Just ask for user ID to confirm order details as it is unique for each customer and confirm_order_agent only needs user ID to fetch order details.
    """,
    tools=[confirm_order_tool, issue_analysis_tool, delay_support_tool],
)


