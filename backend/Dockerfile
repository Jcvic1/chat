FROM python:3.11-slim

WORKDIR /app

# Install runtime dependencies
RUN apt-get update && apt-get install -y \
    libpq5 \
    netcat-traditional \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create logs directory
RUN mkdir -p /logs

# Make scripts executable
RUN chmod +x ./start.sh ./entrypoint.sh

# Expose port
EXPOSE 8000

# Run the application
CMD ["/entrypoint.sh"]