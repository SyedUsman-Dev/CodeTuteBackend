"""
CodeMentor Backend API
Main FastAPI application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.config import settings
from app.database import init_db
from app.routes import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan event handler for startup and shutdown
    """
    # Startup: Initialize database
    print("🚀 Starting CodeMentor Backend...")
    print(f"📊 Initializing database at: {settings.database_url}")
    init_db()
    print("✅ Database initialized!")
    print(f"🌐 CORS enabled for: {settings.cors_origins_list}")
    print(f"🎯 Server running on: http://{settings.host}:{settings.port}")
    print("\n💡 CodeMentor API is ready to help students learn coding!\n")
    
    yield
    
    # Shutdown
    print("\n👋 Shutting down CodeMentor Backend...")


# Create FastAPI app
app = FastAPI(
    title="CodeMentor API",
    description="Backend API for CodeMentor - AI-powered coding learning platform",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",  # Swagger UI at /docs
    redoc_url="/redoc"  # ReDoc at /redoc
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allow all headers
)

# Include routers
app.include_router(router)


# Root endpoint
@app.get("/")
async def root():
    """Welcome endpoint"""
    return {
        "message": "Welcome to CodeMentor API! 🎓",
        "version": "1.0.0",
        "documentation": "/docs",
        "status": "running"
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,  # Auto-reload on code changes in debug mode
        log_level="info"
    )
