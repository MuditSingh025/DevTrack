from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from . import models
from .db import engine
from .routes import auth, activity, dashboard, friends, notifications, insights

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="DevTrack API",
    description="Developer Activity & Productivity Tracker",
    version="1.0.0"
)

# Mount static files under /static so API routes are not blocked
app.mount("/static", StaticFiles(directory="static", html=True), name="static")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify allowed origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers at root so backend examples like /auth/register continue to work
app.include_router(auth.router)
app.include_router(activity.router)
app.include_router(dashboard.router)
app.include_router(friends.router)
app.include_router(notifications.router)
app.include_router(insights.router)

# Also include the same routers under /api for frontend proxy compatibility
app.include_router(auth.router, prefix="/api")
app.include_router(activity.router, prefix="/api")
app.include_router(dashboard.router, prefix="/api")
app.include_router(friends.router, prefix="/api")
app.include_router(notifications.router, prefix="/api")
app.include_router(insights.router, prefix="/api")

@app.get("/")
def read_root():
    return FileResponse("static/index.html")

@app.get("/health")
def health_check():
    return {"status": "healthy"}