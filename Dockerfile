# Use a lightweight Python image
FROM python:3.10-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements file first (for better caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Set the default port (Railway will override this)
ENV PORT=8080

# Start the MCP server using SSE transport
# We use 0.0.0.0 so it can accept external connections from n8n
CMD ["python", "main.py"]
