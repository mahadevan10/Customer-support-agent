def confirm_order(user_id: str) -> dict:
    """A tool to confirm order details based on User ID.
    
    Args:
        user_id (str): The unique identifier for the user.
    Returns:
        dict: A dictionary containing all orders for the user.     
    """
    # Mock database with multiple orders per user
    order_database = {
        'user_01': {
            'orders': [
                {'order_id': 'order_456', 'status': 'Shipped', 'Purchase Date': '2025-11-10', 'Expected Delivery': '2025-11-15', 'items': ['Laptop', 'Mouse']},
                {'order_id': 'order_457', 'status': 'Delivered', 'Purchase Date': '2025-10-25', 'Expected Delivery': '2025-11-01', 'items': ['Keyboard', 'Webcam']},
                {'order_id': 'order_458', 'status': 'Processing', 'Purchase Date': '2025-11-14', 'Expected Delivery': '2025-11-20', 'items': ['Monitor']},
            ]
        },
        'user_02': {
            'orders': [
                {'order_id': 'order_101', 'status': 'Processing', 'Purchase Date': '2025-11-05', 'Expected Delivery': '2025-11-15', 'items': ['Smartphone']},
                {'order_id': 'order_102', 'status': 'Shipped', 'Purchase Date': '2025-11-12', 'Expected Delivery': '2025-11-18', 'items': ['Phone Case', 'Screen Protector']},
            ]
        },
        'user_03': {
            'orders': [
                {'order_id': 'order_789', 'status': 'Delivered', 'Purchase Date': '2025-10-30', 'Expected Delivery': '2025-11-05', 'items': ['Headphones', 'Charger']},
                {'order_id': 'order_790', 'status': 'Cancelled', 'Purchase Date': '2025-11-01', 'Expected Delivery': '2025-11-08', 'items': ['Tablet']},
                {'order_id': 'order_791', 'status': 'Shipped', 'Purchase Date': '2025-11-13', 'Expected Delivery': '2025-11-19', 'items': ['Smart Watch', 'Fitness Band']},
            ]
        },
    }
    
    return order_database.get(user_id, {'error': 'No orders found for this User ID'})

