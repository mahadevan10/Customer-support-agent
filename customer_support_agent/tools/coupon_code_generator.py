import random
import string
from datetime import datetime, timedelta


def generate_coupon_code(username: str, coupon_value: int ) -> dict:
    """Generate a coupon code for a customer.
    
    The coupon code includes:
    - First 5 letters of the username
    - Random alphanumeric characters
    - Discount percentage
    
    Args:
        username (str): The username of the customer (e.g., 'Maddy Johnson')
        coupon_value (int): Coupon value (e.g., 4)
    
    Returns:
        dict: A dictionary containing the generated coupon code.
        (e.g., {'coupon_code': 'MADDY_A7K2Z9_10', 'coupon_value': coupon_value})
    """
    
    
    if not username:
        return {'error': f'No user found with ID: {user_id}'}
    
    # Extract first 5 letters of first name
    first_name = username.split()[0]  # Get first name
    name_prefix = first_name[:5].upper()  # First 5 letters, uppercase
    
    # Generate random alphanumeric suffix (6 characters)
    random_suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    
    # Create coupon code: NAME_PREFIX + RANDOM + DISCOUNT
    # Example: MADDY_A7K2Z9_10
    coupon_code = f"{name_prefix}_{random_suffix}_{coupon_value}"
    
    return {
        'coupon_code': coupon_code,
        'coupon_value': coupon_value,
    }


