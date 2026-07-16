from fastapi import FastAPI

from app.api.routes import router

from app.exceptions.handlers import register_exception_handlers

app = FastAPI(
    title="Face Authentication API",
    version="1.0.0"
)

app.include_router(router)

register_exception_handlers(app)


@app.get("/health")
def health():
    return {
        "status": "ok"
    }