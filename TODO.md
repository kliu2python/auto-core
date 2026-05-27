# AI Automation Factory - Development Todo List

## 1. Mission Control (Task Orchestration)
- [x] **Task Detail Viewer**: Enhanced frontend `Viewer` logic with Click-to-Zoom and integrated AI reasoning (`thought`) into logs.
- [x] **Real-time WebSocket Updates**: Verified `task_websocket` and stabilized live logging with detailed metadata.

## 2. Workshop / Material Registry
- [x] **Library Sync Logic**: Updated `Supervisor` to save metadata and crops into `elements/` directory for automatic syncing.
- [x] **Composer Generation**: Implemented "Generate" button logic to convert UI components into executable tasks.

## 3. Knowledge Base (RAG Engine)
- [x] **RAG Integration Validation**: Verified hybrid retrieval and LLM reranking in `rag_engine.py`.
- [x] **Knowledge Preview**: Added "Library" view and Markdown preview functionality.

## 4. Case Archive
- [x] **Replay/Rerun Functionality**: Bound the "Play" button to a replay engine that creates new tasks with original plans.

## 5. User Management & Admin
- [x] **Role-based UI Access**: Implemented automatic hiding of admin-only tabs for users with the `user` role.
- [x] **Group Management Polish**: Fixed registration dropdown to handle empty group lists gracefully.

## 6. System Integrity
- [x] **AI Server Health Status**: Integrated periodic health checks into the sidebar with visual status indicators.
- [x] **Robust Error Handling**: Implemented `Auth.fetch` global interceptor for centralized error toasting and session management.
