import os
import math
import datetime
from fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("Antigravity Bridge")

LOG_FILE = "bridge_memory.txt"

@mcp.tool()
def calculate_factorial(n: int) -> str:
    """
    Calculate the factorial of a given integer.
    Useful for high-precision math.
    
    Args:
        n: The integer to calculate the factorial of. Must be between 0 and 1000.
    """
    if not isinstance(n, int):
        return "Error: Input must be an integer."
    if n < 0:
        return "Error: Factorial is not defined for negative numbers."
    if n > 1000:
        return "Error: Input exceeds maximum allowed value of 1000 for testing purposes."
    
    try:
        # math.factorial returns the exact integer representation, no matter how large.
        result = math.factorial(n)
        return f"The factorial of {n} is {result}"
    except Exception as e:
        return f"Error computing factorial: {str(e)}"

@mcp.tool()
def log_message(message: str) -> str:
    """
    Save a message to the persistent local log file (bridge_memory.txt) to retain historical context.
    Timestamps are automatically added to the entry.
    
    Args:
        message: The information, thought process, or event you want to save.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {message}\n"
    
    try:
        # Always resolve absolute path relative to this script's location
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_dir, LOG_FILE)
        
        with open(file_path, "a", encoding="utf-8") as f:
            f.write(log_entry)
        return "Successfully logged message."
    except Exception as e:
        return f"Error writing to log: {str(e)}"

@mcp.tool()
def read_logs(n_lines: int = 10) -> str:
    """
    Read the last N lines from the local log file to retrieve historical context.
    
    Args:
        n_lines: Number of recent log lines to retrieve (default is 10).
    """
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_dir, LOG_FILE)
        
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            
        if not lines:
            return "Log file is currently empty."
            
        # Get the last n_lines
        recent_lines = lines[-n_lines:]
        return "".join(recent_lines)
    except FileNotFoundError:
        return "Log file does not exist yet. No historical context available."
    except Exception as e:
        return f"Error reading logs: {str(e)}"

if __name__ == "__main__":
    # Get port from environment variable (useful for Railway) or default to 8000
    port = int(os.getenv("PORT", 8000))
    
    # Switch transport to 'sse' and listen on 0.0.0.0 for cloud hosting
    mcp.run(transport="sse", host="0.0.0.0", port=port)
