from fastapi import FastAPI

app = FastAPI(
    title="ResumeMatch AI",
    description="AI-powered Resume & Job Matching Platform",
    version="0.1.0"
)

@app.get("/")
async def root():
    return {
        "message": "ResumeMatch AI Backend is Running 🚀"
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }