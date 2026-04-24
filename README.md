# AI Automation Factory (ai-gui-auto-core)
# End-to-End Automation Agent (auto-core)

The End-to-End Automation Agent is a decoupled, AI-driven automation framework. It utilizes multimodal Large Language Models (LLMs) for visual perception, strategic planning, and autonomous execution. The system is designed to automate complex tasks across various interfaces without relying on brittle DOM selectors by leveraging computer vision and AI reasoning.

## Core Features

### Autonomous Agent Loop
- Planner: Generates high-level strategic plans based on user-defined goals and environmental context.
- Thinker: Performs multimodal AI reasoning to decide actions based on live visual state captures and screenshots.
- Supervisor: Orchestrates the execution loop between the host system and isolated browser environments.
- Prosecutor: Validates execution results against expected outcomes to ensure mission success.

### Mission Control and Orchestration
- Mission Dashboard: Real-time tracking of all automation tasks with status updates (Planning, Running, Completed, Failed).
- Mission Sharing: Ability to share specific missions with other members of the same organization group by toggling public visibility.
- Strategic Audit: Users can review and modify AI-generated plans before execution begins.
- Live Execution Streaming: WebSocket-based live logs and screenshot streaming during the execution phase.

### Knowledge and RAG Integration
- RAG Engine: Knowledge retrieval system using LlamaIndex and BM25 to provide product-specific context (e.g., FortiOS or FortiIsolator documentation).
- Knowledge Assistant: A chat interface for querying technical documentation to assist in mission planning.
- Library Management: Browser-based access to stored markdown documentation used by the AI engine.

### Material Registry and Workshop
- UI Component Library: A repository of UI patterns and component images used for template matching and visual recognition.
- Mission Composer: A visual workshop where users can build automation flows by dragging and dropping UI components, tools, and macros.
- Automated Material Capture: Ability to save specific UI elements from execution reports directly into the group library for future use.

### Security and Asset Management
- Credentials Vault: Secure management of product credentials partitioned by user groups.
- Group-Based RBAC: Role-Based Access Control ensuring users only access missions, assets, and credentials within their assigned groups.
- Case Archive: Conversion of successful execution timelines into reusable Python scripts and archived test cases.

### Visual Architecture
- Optimized Layout: Enhanced UI width for wide-screen monitors (up to 1800px) to maximize effective data display.
- Multimodal History: Detailed execution reports including thought processes, action decisions, and visual snapshots for every step.

## Technical Stack
- Backend: FastAPI (Python 3.11+)
- Task Queue: Celery with Redis (Sentinel Mode supported)
- Database: SQLAlchemy with SQLite support
- Vision and Browser: OpenCV and Playwright
- AI Integration: OpenAI Multimodal API or compatible custom endpoints
- Knowledge Retrieval: LlamaIndex with BM25 reranking

## System Components

### FastAPI Backend (app/api/)
Handles RESTful API requests and WebSocket connections for task orchestration and real-time observation.

### Celery Worker (app/engine/worker.py)
Processes asynchronous tasks including AI planning, automation execution, and RAG-based knowledge querying.

### Docker Executor (app/engine/docker_executor.py)
Manages isolated automation-factory-executor containers to provide safe and scalable browser environments.

## Installation and Execution

### Dependencies
1. Install Python requirements: pip install -r requirements.txt
2. Install Playwright browser engines: playwright install chromium

### Environment Variables
Ensure OPENAI_API_KEY and REDIS_URL are correctly configured in the environment or .env file.

### Running the Stack
- Full Stack with Docker: docker-compose up --build
- Backend Only: python main.py
- Worker Only: celery -A app.core.celery_app worker --loglevel=info -P solo

## Development Conventions
- Line Limit: 80 characters (PEP8 compliant)
- Type Hinting: Mandatory for all function signatures
- Logging: Use the established tracing system with task_id context
- Testing: All new features and bug fixes must be accompanied by unit or integration tests

## 📜 Engineering Mandates
For critical lessons learned, mistake avoidance strategies, and global engineering mandates for this project, please refer to [GEMINI.md](./GEMINI.md).
