"""
Run script for CodeMentor Backend
Simple way to start the server
"""
import uvicorn
from app.config import settings

if __name__ == "__main__":
    print("🎓 Starting CodeMentor Backend Server...")
    print(f"📡 Server will run on: http://{settings.host}:{settings.port}")
    print(f"📚 API Documentation: http://{settings.host}:{settings.port}/docs")
    print("\nPress CTRL+C to stop the server\n")
    
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=True,  # Auto-reload on file changes
        log_level="info"
    )
