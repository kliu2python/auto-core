FROM python:3.11-slim

# Install system dependencies (required for Playwright and OpenCV)
RUN apt-get update && apt-get install -y \
    libglib2.0-0 \
    libnss3 \
    libnspr4 \
    libatk1.0-0t64 \
    libatk-bridge2.0-0 \
    libcups2 \
    libdrm2 \
    libdbus-1-3 \
    libxcb1 \
    libxkbcommon0 \
    libx11-6 \
    libxcomposite1 \
    libxdamage1 \
    libxext6 \
    libxfixes3 \
    libxrandr2 \
    libgbm1 \
    libpango-1.0-0 \
    libcairo2 \
    libasound2 \
    curl \
    gnupg \
    && rm -rf /var/lib/apt/lists/*

# Install Node.js
RUN curl -fsSL https://deb.nodesource.com/setup_20.x | bash - \
    && apt-get install -y nodejs \
    && rm -rf /var/lib/apt/lists/*

# Install agent-browser CLI
RUN npm install -g agent-browser

# Install agent-mobile CLI for device availability checks in the API server
RUN pip install agent-mobile --index-url https://git14.qa.fortinet-us.com/api/v4/projects/248/packages/pypi/simple
ARG AGENT_MOBILE_API_BASE_URL=http://10.160.13.117:8080
RUN printf '%s\n' "${AGENT_MOBILE_API_BASE_URL}" | agent-mobile init

WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
# Add RAG-related packages to ensure completeness
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir celery[redis] httpx llama-index-core llama-index-embeddings-ollama llama-index-llms-ollama llama-index-llms-openai-like langchain-text-splitters rank_bm25 colorama

# Install Playwright browsers
RUN playwright install chromium

# Copy code
COPY . .

# Expose port
EXPOSE 8000

# Default command (overridden by docker-compose)
CMD ["python", "main.py"]
