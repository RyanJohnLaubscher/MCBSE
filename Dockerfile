# MCBSE Docker Image
# Multi-Channel Biosemiotic Engine - Containerized Deployment

FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    libgomp1 \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements first for layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy package
COPY mcbse/ ./mcbse/
COPY examples/ ./examples/
COPY tests/ ./tests/
COPY docs/ ./docs/
COPY setup.py .
COPY README.md .

# Install package
RUN pip install -e .

# Create non-root user
RUN useradd -m -u 1000 mcbse && chown -R mcbse:mcbse /app
USER mcbse

# Expose port for API (if used)
EXPOSE 8000

# Default command
CMD ["python", "-c", "from mcbse import CognitiveEngine; print('MCBSE ready')"]