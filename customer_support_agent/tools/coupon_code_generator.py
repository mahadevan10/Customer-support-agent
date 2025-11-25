import random
import string
from google.adk.tools import ToolContext

def generate_coupon_code(
    username: str, 
    coupon_value: int, 
    order_id: str,            
    tool_context: ToolContext  
) -> dict:
    """Generate a coupon code for a customer, ensuring only one per order.
    
    Args:
        username (str): The username (e.g., 'Maddy Johnson').
        coupon_value (int): Coupon value (e.g., 4).
        order_id (str): The Order ID to check against duplicate requests.
        tool_context (ToolContext): The shared state memory.
    
    Returns:
        dict: The generated code OR an error if already issued.
    """
    
    # --- STEP 1: CHECK LOCK (Read from State) ---
    # We look for a dictionary called "issued_coupons" in the session state
    issued_coupons = tool_context.state.get("issued_coupons", {})
    
    # If this order_id already exists in the dictionary, STOP.
    if order_id in issued_coupons:
        existing_code = issued_coupons[order_id]
        return {
            'status': 'error',
            'error_type': 'duplicate_request',
            'message': f'A coupon has already been issued for Order {order_id}.',
            'existing_coupon_code': existing_code
        }

    # --- STEP 2: GENERATE (Your Original Logic) ---
    if not username:
        return {'status': 'error', 'message': 'Username is required.'}
    
    # Extract first 5 letters of first name
    first_name = username.split()[0]
    name_prefix = first_name[:5].upper()
    
    # Generate random alphanumeric suffix (6 characters)
    random_suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    
    # Create coupon code: NAME_PREFIX + RANDOM + DISCOUNT
    coupon_code = f"{name_prefix}_{random_suffix}_{coupon_value}"
    
    # --- STEP 3: SAVE LOCK (Write to State) ---
    # Save this new code mapped to the order_id
    issued_coupons[order_id] = coupon_code
    
    # Update the state so future calls will see it
    tool_context.state["issued_coupons"] = issued_coupons
    
    return {
        'status': 'success',
        'coupon_code': coupon_code,
        'coupon_value': coupon_value,
        'order_id': order_id
    }