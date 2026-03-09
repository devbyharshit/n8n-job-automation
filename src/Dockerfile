# Use official Python Debian-based image for better compatibility
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install build dependencies for Python packages that need compilation
# - gcc, g++, build-essential: Required for pandas and other C/C++ extensions
# - libffi-dev: Required for cryptography packages
# - curl: For health checks
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    g++ \
    build-essential \
    libffi-dev \
    curl \
    wget \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better Docker layer caching
COPY requirements.txt .

# Install Python dependencies
RUN pip3 install --no-cache-dir -r requirements.txt

# Copy application code
COPY main.py .

# Expose port 8000 for the unified service
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Run the application without reload mode to avoid multiprocessing issues in production
CMD ["python3", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
