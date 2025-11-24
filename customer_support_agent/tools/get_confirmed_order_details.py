from google.adk.tools import ToolContext

def get_confirmed_order_details(tool_context: ToolContext) -> dict:
    """Retrieves the currently active confirmed order from the shared state.
    
    Returns:
        dict: The order details and user info, or an error if none exists.
    """
    # 1. Access the specific key we saved earlier
    active_context = tool_context.state.get("active_context")

    # 2. Handle case where no order was selected yet
    if not active_context:
        return {
            "status": "error",
            "message": "No active order found. Please ask the user to confirm an order first."
        }

    # 3. Return the data so the Agent can "read" it
    return {
        "status": "success",
        "data": active_context
    }