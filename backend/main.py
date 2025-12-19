from fastapi import FastAPI
from .api.tasks import router as tasks_router
from .config import settings

app = FastAPI(
    title=settings.app_name,
    description="API для управления задачами.",
    version=settings.version,
    debug=settings.debug,
)

app.include_router(tasks_router)

@app.get("/health")
def health_check():
    return {"status": "ok", "message": "Task Manager API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=settings.debug)