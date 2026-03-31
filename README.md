# AI Automation Factory (ai-gui-auto-core)

A decoupled, AI-driven GUI automation framework that leverages multimodal LLMs for visual perception, strategic planning, and autonomous execution. The system provides an interactive environment for generating and running visual-based test scripts with a focus on technical transparency and resilience.

## Overview

The **AI Automation Factory** is designed for QA Engineers to automate complex GUI tasks without relying on brittle DOM selectors. By using AI-driven coordinate mapping and OpenCV-based material matching, it creates robust automation that "sees" the interface much like a human does.

### Key Features

*   **Visual-First Automation:** Minimizes reliance on HTML/DOM by using computer vision and AI reasoning.
*   **Supervisor-Thinker-Prosecutor Loop:**
    *   **Supervisor:** Orchestrates the high-level mission and manages the execution flow.
    *   **Thinker:** Analyzes visual states to decide the next action (click, type, scroll, etc.).
    *   **Prosecutor:** Validates the outcome of each step against the mission goals.
*   **Precision RAG Engine:** Integrates a Retrieval-Augmented Generation (RAG) system to provide the AI with deep product knowledge, ensuring accurate interactions with complex enterprise software.
*   **Material Library:** A systematic repository for reusable UI components, enabling stable cross-environment identification.
*   **Automatic Script Generation:** Converts successful AI-led executions into reusable `pytest` scripts.
*   **Scalable Architecture:** Built with FastAPI, Celery for asynchronous tasking, and Redis Sentinel for high-availability state management.

## Architecture

The system operates in a decoupled 4-layer architecture:
1.  **Driver:** Playwright-based browser control running within isolated Docker containers.
2.  **Service:** FastAPI backend handling task orchestration, RAG retrieval, and Material Library management.
3.  **API:** RESTful and WebSocket endpoints for real-time interaction and observation.
4.  **SDK/CLI:** Integrated tools for generating and running visual-based test scripts.

## Technology Stack

*   **Backend:** FastAPI (Python 3.11+)
*   **Task Queue:** Celery + Redis (Sentinel Mode)
*   **AI Models:** OpenAI Multimodal (Vision-enabled)
*   **Vision Engine:** OpenCV + Playwright
*   **Knowledge Base:** LlamaIndex + BM25 Retrieval
*   **Containerization:** Docker + Docker Compose

## Getting Started

### Prerequisites

*   Python 3.11+
*   Docker & Docker Compose
*   OpenAI API Key (configured in environment)

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-repo/ai-gui-auto-core.git
    cd ai-gui-auto-core
    ```

2.  **Install local dependencies (for development):**
    ```bash
    pip install -r requirements.txt
    playwright install chromium
    ```

3.  **Configure environment:**
    Create a `.env` file or export the following:
    ```bash
    OPENAI_API_KEY=your_key_here
    REDIS_MODE=sentinel
    REDIS_SENTINELS=sentinel1:26379,sentinel2:26379
    ```

### Running with Docker Compose

The easiest way to start the entire stack is using Docker Compose:

```bash
docker-compose up --build
```

This will start:
*   **mymaster/redis-replica:** Primary-replica Redis setup.
*   **sentinel1/sentinel2:** High-availability monitors for Redis.
*   **server:** The FastAPI backend (accessible at `http://localhost:8000`).
*   **worker:** The Celery worker for AI planning and execution.

## Usage

1.  **Access the Dashboard:** Open `http://localhost:8000` to access the technical UI.
2.  **Define a Mission:** Enter a target URL and a goal (e.g., "Login and create a new firewall policy").
3.  **AI Planning:** The system will generate a multi-step strategic plan.
4.  **Review & Execute:** Review the plan and click "Execute". Watch the AI-driven container perform the task in real-time via the WebSocket feed.
5.  **Export Script:** Once complete, export the execution as a `pytest` script for integration into your CI/CD pipeline.

## Development Conventions

*   **PEP8 Compliance:** All Python code must strictly adhere to PEP8 with an 80-character line limit.
*   **Logging:** Use the enhanced tracing system (Trace IDs and Task IDs) for all backend logs.
*   **Prompts:** Update system reasoning by modifying markdown files in the `prompts/` directory.
*   **Testing:** New features should be validated through the integrated `pytest` runner.

## License

This project is licensed under the MIT License - see the LICENSE file for details.
