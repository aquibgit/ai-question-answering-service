from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="AI QA Service",
    version="1.0.0"
)

app.include_router(router)

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


app = FastAPI(
    title="AI QA Service",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "AI QA Service Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


app.include_router(router)