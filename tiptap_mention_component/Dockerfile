# Multi-stage build for the Tiptap Mention Component

# Stage 1: Build the React component
FROM node:18-alpine AS node-builder

WORKDIR /app

# Copy package files
COPY package*.json ./
COPY webpack.config.js ./
COPY .babelrc ./

# Install Node dependencies
RUN npm install

# Copy source files
COPY src/ ./src/

# Build the React component
RUN npm run build

# Stage 2: Create the final image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy Python requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --upgrade pip setuptools wheel && \
    pip install -r requirements.txt

# Copy the entire project
COPY . .

# Copy built React component from stage 1
COPY --from=node-builder /app/build ./build/

# Expose the port
EXPOSE 8050

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8050/ || exit 1

# Run the demo application
CMD ["python", "demo/app.py"]
