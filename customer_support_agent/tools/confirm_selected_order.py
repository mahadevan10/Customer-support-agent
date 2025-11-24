from google.adk.tools import ToolContext
from ..database import user_database

def confirm_selected_order(
    user_id: str, 
    selected_order_id: str,
    tool_context: ToolContext
) -> dict:
    """Confirm the selected order and save all details to a single state key."""
    
    # 1. Get User Data
    user_data = user_database.get(user_id)
    if not user_data:
        return {
            'status': 'error',
            'error': f'No user found with ID: {user_id}'
        }
    
    # 2. Find the Selected Order
    orders = user_data.get('orders', [])
    selected_order = next(
        (order for order in orders if order['order_id'] == selected_order_id),
        None
    )
    
    if not selected_order:
        return {
            'status': 'error',
            'error': f'Order {selected_order_id} not found.'
        }
    
    # 3. Construct the Session Context Dictionary
    # We group all relevant data into one clean dictionary structure
    session_context = {
        "user_info": {
            "id": user_id,
            "name": user_data.get('name'),
            "email": user_data.get('email'),
            "membership_tier": user_data.get('membership_tier')
        },
        "order_info": selected_order,
        "meta": {
            "confirmation_status": "confirmed",
            "selection_method": "manual_confirm"
        }
    }

    # 4. Save to State Space (Single Key)
    # Other agents can now access specific fields like:
    # state["temp:active_context"]["user_info"]["email"]
    tool_context.state["active_context"] = session_context
    
    return {
        'status': 'success',
        'message': f'Order {selected_order_id} confirmed.',
        'saved_data': session_context
    }