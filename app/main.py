from fastapi import FastAPI
from app.db.database import Base, engine
from app.api.endpoints import router as api_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Resume Screener API",
    description="Intermediate lightweight NLP API for matching resumes against job descriptions",
    version="1.0.0"
)

app.include_router(api_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)