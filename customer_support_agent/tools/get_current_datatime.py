def get_current_datetime() -> dict:
    """A tool to get the current date and time.
    
    Returns:
        str: The current date and time in ISO 8601 format.
    """
    from datetime import datetime
    return {'current_datetime': datetime.now().isoformat()}

