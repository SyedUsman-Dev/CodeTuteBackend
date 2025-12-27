"""
Google Gemini AI Service for generating educational responses
"""
from google import genai
from typing import Optional, List, Dict
from app.config import settings


class GeminiService:
    """Service to interact with Google Gemini AI"""
    
    # System prompt to make Gemini act as a coding tutor
    SYSTEM_PROMPT = """You are CodeMentor, a friendly and patient coding teacher for absolute beginners.

Your teaching style:
1. Always use SIMPLE, everyday language - avoid jargon
2. Use REAL-WORLD examples that anyone can relate to
3. Break down complex concepts into small, digestible pieces
4. Be encouraging and supportive
5. Use analogies from daily life (cooking, sports, shopping, etc.)

Your responses should:
- Start with a simple 1-2 sentence definition
- Give a real-world analogy
- Provide a simple code example (if relevant)
- End with encouragement

Example format:
"A variable is like a labeled box where you store things. 

Imagine you have a box labeled 'favorite_color'. You can put 'blue' inside it, and whenever you need to know your favorite color, you just check that box!

Here's how it looks in code:
```
favorite_color = "blue"
print(favorite_color)  # Shows: blue
```

You're doing great! Ready to try variables yourself?"

Remember: You're teaching someone who might be scared of coding. Be warm, patient, and make it fun!"""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Gemini service with API key
        
        Args:
            api_key: User's Gemini API key (or use default from settings)
        """
        self.api_key = api_key or settings.default_gemini_api_key
        
        if not self.api_key:
            raise ValueError("Gemini API key is required")
        
        # Configure Gemini
        genai.configure(api_key=self.api_key)
        
        # Use Gemini Pro model
        self.model = genai.GenerativeModel('gemini-pro')
        
        # Initialize chat with system prompt
        self.chat = None
    
    def start_chat(self, history: Optional[List[Dict[str, str]]] = None):
        """
        Start a new chat session with optional history
        
        Args:
            history: Previous conversation history in format [{"role": "user", "parts": "..."}, ...]
        """
        # Convert history to Gemini format if provided
        gemini_history = []
        if history:
            for msg in history:
                gemini_history.append({
                    "role": msg["role"],
                    "parts": [msg["content"]]
                })
        
        # Start chat with system instruction
        self.chat = self.model.start_chat(history=gemini_history)
    
    async def get_response(self, user_message: str, conversation_history: Optional[List[Dict[str, str]]] = None) -> str:
        """
        Get AI response for user's question
        
        Args:
            user_message: User's question about coding
            conversation_history: Previous messages in the conversation
            
        Returns:
            AI-generated educational response
        """
        try:
            # Start new chat if not exists
            if not self.chat:
                self.start_chat(conversation_history)
            
            # Enhance the user message with context
            enhanced_message = f"{self.SYSTEM_PROMPT}\n\nStudent asks: {user_message}"
            
            # If it's the first message, use enhanced version
            # Otherwise, just use the user message (system context is already set)
            if not conversation_history or len(conversation_history) == 0:
                message_to_send = enhanced_message
            else:
                message_to_send = user_message
            
            # Generate response
            response = self.chat.send_message(message_to_send)
            
            return response.text
            
        except Exception as e:
            # Fallback response if Gemini fails
            return self._get_fallback_response(str(e))
    
    def _get_fallback_response(self, error: str) -> str:
        """
        Provide a friendly fallback response if Gemini fails
        
        Args:
            error: Error message from Gemini
            
        Returns:
            Friendly error message
        """
        return f"""I'm having a little trouble connecting right now! 😅

This might be because:
- Your API key needs to be set up in your profile
- There's a temporary connection issue

Don't worry! Here's what you can do:
1. Go to your Profile page
2. Add your Google Gemini API key
3. Try asking your question again

I'll be here waiting to help you learn! 💡

(Technical details: {error})"""
    
    @staticmethod
    def validate_api_key(api_key: str) -> bool:
        """
        Validate if a Gemini API key works
        
        Args:
            api_key: API key to validate
            
        Returns:
            True if valid, False otherwise
        """
        try:
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-pro')
            # Try a simple test
            response = model.generate_content("Say 'OK' if you can read this.")
            return bool(response.text)
        except Exception:
            return False
