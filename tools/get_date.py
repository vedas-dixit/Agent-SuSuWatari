from langchain.tools import tool
from datetime import datetime

@tool
def get_current_date():
    """Get the current date and time in ISO 8601 format."""
    return datetime.now().isoformat()