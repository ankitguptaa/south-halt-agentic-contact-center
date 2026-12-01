from fastapi import FastAPI

app = FastAPI(
    title="South Halt Agentic Contact Center",
    version="0.1.0",
    description="Multi-agent AI contact center platform"
)


@app.get("/")
def home():
    return {
        "application": "South Halt Agentic Contact Center",
        "status": "running",
        "version": "0.1.0"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "contact-center-api"
    }