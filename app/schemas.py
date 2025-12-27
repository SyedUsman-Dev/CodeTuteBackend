"""
Pydantic schemas for request/response validation
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime


# Chat Schemas
class ChatRequest(BaseModel):
    """Request model for chat endpoint"""
    message: str = Field(..., min_length=1, max_length=2000, description="User's question or message")
    api_key: Optional[str] = Field(None, description="User's Gemini API key")
    conversation_id: Optional[int] = Field(None, description="ID of existing conversation to continue")
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "What is a variable in programming?",
                "api_key": "your-gemini-api-key"
            }
        }


class ChatResponse(BaseModel):
    """Response model for chat endpoint"""
    response: str = Field(..., description="AI-generated response")
    conversation_id: Optional[int] = Field(None, description="ID of the conversation")
    
    class Config:
        json_schema_extra = {
            "example": {
                "response": "A variable is like a labeled box where you can store information...",
                "conversation_id": 123
            }
        }


# User Schemas
class UserAPIKeyRequest(BaseModel):
    """Request to save user's API key"""
    api_key: str = Field(..., min_length=20, description="User's Gemini API key")
    
    class Config:
        json_schema_extra = {
            "example": {
                "api_key": "AIzaSyC..."
            }
        }


class UserAPIKeyResponse(BaseModel):
    """Response after saving API key"""
    success: bool
    message: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "message": "API key saved successfully"
            }
        }


# History Schemas
class MessageHistory(BaseModel):
    """Individual message in history"""
    role: str
    content: str
    created_at: datetime


class ConversationHistory(BaseModel):
    """Conversation with messages"""
    id: int
    title: Optional[str]
    topic: Optional[str]
    created_at: datetime
    messages: List[MessageHistory] = []


class HistoryResponse(BaseModel):
    """Response with user's learning history"""
    conversations: List[ConversationHistory]
    total: int
    
    class Config:
        json_schema_extra = {
            "example": {
                "conversations": [
                    {
                        "id": 1,
                        "title": "Learning about variables",
                        "topic": "variables",
                        "created_at": "2024-01-15T10:30:00Z",
                        "messages": []
                    }
                ],
                "total": 1
            }
        }


# Health Check Schema
class HealthCheck(BaseModel):
    """Health check response"""
    status: str = "healthy"
    version: str = "1.0.0"
    message: str = "CodeMentor API is running"
