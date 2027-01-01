
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.auth import router as auth_router
from app.routes.interview import router as interview_router
from app.routes.questions import router as question_router
from app.routes.test_case import router as test_case_router
from app.routes.submission import router as submission_router
from app.routes.user import router as user_router

app = FastAPI(
    title="Technical Interview Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(interview_router)
app.include_router(question_router)
app.include_router(test_case_router)
app.include_router(submission_router)
app.include_router(user_router)


@app.get("/")
def home():
    return {"message": "Interview Platform API is running"}

