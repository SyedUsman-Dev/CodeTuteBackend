"""
API Routes for CodeMentor Backend
"""
from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app.schemas import (
    ChatRequest, ChatResponse,
    UserAPIKeyRequest, UserAPIKeyResponse,
    HistoryResponse, ConversationHistory, MessageHistory,
    HealthCheck
)
from app.models import User, Conversation, Message
from app.gemini_service import GeminiService
from datetime import datetime

# Create API router
router = APIRouter()


@router.get("/", response_model=HealthCheck)
async def health_check():
    """Health check endpoint"""
    return HealthCheck()


@router.post("/api/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    db: Session = Depends(get_db)
):
    """
    Main chat endpoint - processes user's question and returns AI response
    
    This endpoint:
    1. Takes user's message and their API key
    2. Uses Google Gemini to generate educational response
    3. Saves conversation to database (if user is authenticated)
    4. Returns AI response in beginner-friendly language
    """
    try:
        # Validate API key is provided
        if not request.api_key:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="API key is required. Please add your Gemini API key in the Profile page."
            )
        
        # Initialize Gemini service with user's API key
        gemini = GeminiService(api_key=request.api_key)
        
        # Get conversation history if continuing existing conversation
        conversation_history = []
        if request.conversation_id:
            messages = db.query(Message).filter(
                Message.conversation_id == request.conversation_id
            ).order_by(Message.created_at).all()
            
            conversation_history = [
                {"role": msg.role, "content": msg.content}
                for msg in messages
            ]
        
        # Get AI response
        ai_response = await gemini.get_response(
            user_message=request.message,
            conversation_history=conversation_history
        )
        
        # TODO: Save conversation to database (implement when user auth is ready)
        # For now, just return the response
        
        return ChatResponse(
            response=ai_response,
            conversation_id=request.conversation_id
        )
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred: {str(e)}"
        )


@router.post("/api/user/api-key", response_model=UserAPIKeyResponse)
async def save_api_key(
    request: UserAPIKeyRequest,
    db: Session = Depends(get_db)
):
    """
    Save user's Gemini API key (encrypted in production)
    
    This endpoint:
    1. Validates the API key works
    2. Saves it to database (would be encrypted in production)
    3. Returns success confirmation
    """
    try:
        # Validate API key works
        is_valid = GeminiService.validate_api_key(request.api_key)
        
        if not is_valid:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid API key. Please check your Gemini API key and try again."
            )
        
        # TODO: Save to database with encryption
        # For now, just return success
        # In production: encrypt the API key before storing
        
        return UserAPIKeyResponse(
            success=True,
            message="API key saved successfully! You can now start learning."
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to save API key: {str(e)}"
        )


@router.get("/api/user/history", response_model=HistoryResponse)
async def get_learning_history(
    user_id: Optional[int] = None,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """
    Get user's learning history
    
    Returns:
    - List of past conversations
    - Topics discussed
    - Timestamps
    """
    try:
        # TODO: Implement when user authentication is ready
        # For now, return empty history
        
        return HistoryResponse(
            conversations=[],
            total=0
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch history: {str(e)}"
        )


@router.post("/api/quiz")
async def generate_quiz(
    topic: str,
    api_key: str,
    difficulty: str = "beginner"
):
    """
    Generate a simple quiz on a topic (future feature)
    
    Args:
        topic: Topic to quiz on
        api_key: User's Gemini API key
        difficulty: Quiz difficulty level
        
    Returns:
        Quiz questions with multiple choice answers
    """
    try:
        gemini = GeminiService(api_key=api_key)
        
        quiz_prompt = f"""Generate a simple multiple-choice quiz question about {topic} for absolute beginners.

Format:
Question: [question text]
A) [option]
B) [option]
C) [option]
D) [option]
Correct Answer: [letter]
Explanation: [why this is correct]

Keep it fun and encouraging!"""

        response = await gemini.get_response(quiz_prompt)
        
        return {"quiz": response}
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate quiz: {str(e)}"
        )


@router.get("/api/examples/{topic}")
async def get_examples(
    topic: str,
    api_key: str,
):
    """
    Get additional real-world examples for a topic (future feature)
    
    Args:
        topic: Coding topic to get examples for
        api_key: User's Gemini API key
        
    Returns:
        More examples in simple language
    """
    try:
        gemini = GeminiService(api_key=api_key)
        
        examples_prompt = f"""Give me 3 different real-world examples to explain {topic} to a complete beginner.

Make each example relate to:
1. Something from daily life
2. Something fun or interesting
3. Something practical they use everyday

Keep it simple and encouraging!"""

        response = await gemini.get_response(examples_prompt)
        
        return {"examples": response}
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get examples: {str(e)}"
        )
