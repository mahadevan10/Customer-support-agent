from datetime import datetime
from google.adk.tools import ToolContext

import os
import ast

from ..database import user_database



def get_order(user_id: str, tool_context: ToolContext) -> dict:
    """Fetch the latest 5 orders for a user.
    
    Args:
        user_id (str): The user's ID to fetch orders for.
        tool_context (ToolContext): Context for accessing state.
        
    Returns:
        dict: User details and latest 5 orders, or confirmation status.
    """

   
    # Check if we already have a confirmed order in state
    if tool_context.state.get("current_order_id"):
        return {
            'status': 'already_confirmed',
            'message': 'Order already confirmed in state space',
            'order_id': tool_context.state.get("current_order_id"),
            'user_id': tool_context.state.get("current_user_id"),
            'customer_name': tool_context.state.get("current_customer_name")
        }
    
    # Get user data from database
    user_data = user_database.get(user_id)
    if not user_data:
        return {
            'status': 'error',
            'error': f'No user found with ID: {user_id}'
        }

    # Extract user details
    user_details = {
        'user_id': user_id,
        'name': user_data.get('name'),
        'membership_tier': user_data.get('membership_tier'),
        'email': user_data.get('email'),
    }

    orders = user_data.get('orders', [])
    
    # Sort orders by Purchase Date descending
    orders_sorted = sorted(
        orders, 
        key=lambda o: datetime.strptime(o['Purchase Date'], "%Y-%m-%d"), 
        reverse=True
    )
    latest_5_orders = orders_sorted[:5]

    # Store user details in temporary state for later use
    tool_context.state["pending_user_id"] = user_id
    tool_context.state["pending_email"] = user_details['email']
    tool_context.state["pending_name"] = user_details['name']
    tool_context.state["pending_membership"] = user_details['membership_tier']

    return {
        'status': 'pending_selection',
        'user_details': user_details,
        'latest_orders': latest_5_orders,
        'message': 'Latest orders fetched. Please ask user to select which order they need help with.'
    }