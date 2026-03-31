from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
from app.core.config import REPORTS_DIR, LIB_DIR
from app.core.database import init_db
from app.core.logging_config import setup_logging, TracingMiddleware

# 1. Initialize enhanced logging system
setup_logging()

app = FastAPI(title="AI Automation Factory")

# 2. Inject tracing middleware
app.add_middleware(TracingMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

init_db()

app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/reports", StaticFiles(directory="reports"), name="reports")
app.mount("/library", StaticFiles(directory="material_library", html=True), name="library")

app.include_router(router)

@app.get("/")
async def root():
    from fastapi.responses import FileResponse
    return FileResponse("static/index.html")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
