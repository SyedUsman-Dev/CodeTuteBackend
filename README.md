# 🎓 CodeMentor Backend API

Python FastAPI backend for CodeMentor - AI-powered coding learning platform for beginners.

## ✨ Features

- 🤖 **Google Gemini AI Integration** - Uses Gemini Pro for educational responses
- 💬 **Chat-based Learning** - RESTful API for conversational learning
- 🔐 **User API Key Management** - Each user uses their own Gemini API key
- 📚 **Learning History** - Track topics and conversations (coming soon)
- 🎯 **Beginner-Friendly** - Responses tailored for absolute beginners
- 🌍 **Real-world Examples** - Concepts explained with everyday analogies

## 🛠️ Tech Stack

- **FastAPI** - Modern, fast Python web framework
- **Google Gemini AI** - Advanced AI for educational responses
- **SQLAlchemy** - ORM for database operations
- **SQLite** - Database (can upgrade to PostgreSQL)
- **Pydantic** - Data validation and settings
- **Uvicorn** - ASGI server

## 📋 Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Google Gemini API key (for testing)

## 🚀 Quick Start

### Step 1: Clone and Navigate

```bash
cd codementor-backend
```

### Step 2: Create Virtual Environment

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment

Create a `.env` file in the root directory:

```bash
cp .env.example .env
```

Edit `.env` and add your configuration:

```env
# Backend Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=True

# CORS Origins (your Next.js frontend)
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000

# Database
DATABASE_URL=sqlite:///./codementor.db

# Optional: Default Gemini API Key (for testing)
DEFAULT_GEMINI_API_KEY=your-gemini-api-key-here

# Security
SECRET_KEY=generate-with-openssl-rand-hex-32
```

### Step 5: Run the Server

```bash
python run.py
```

The server will start at: `http://localhost:8000`

## 📚 API Documentation

Once the server is running, visit:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔌 API Endpoints

### Health Check
```http
GET /
```
Check if the API is running.

### Chat Endpoint
```http
POST /api/chat
Content-Type: application/json

{
  "message": "What is a variable?",
  "api_key": "your-gemini-api-key",
  "conversation_id": null
}
```

**Response:**
```json
{
  "response": "A variable is like a labeled box...",
  "conversation_id": 123
}
```

### Save API Key
```http
POST /api/user/api-key
Content-Type: application/json

{
  "api_key": "your-gemini-api-key"
}
```

**Response:**
```json
{
  "success": true,
  "message": "API key saved successfully!"
}
```

### Get Learning History
```http
GET /api/user/history?user_id=123&limit=10
```

**Response:**
```json
{
  "conversations": [],
  "total": 0
}
```

## 🧪 Testing the API

### Using cURL

**Test health check:**
```bash
curl http://localhost:8000/
```

**Test chat endpoint:**
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What is a loop?",
    "api_key": "your-gemini-api-key"
  }'
```

### Using Python Requests

```python
import requests

# Test chat
response = requests.post(
    "http://localhost:8000/api/chat",
    json={
        "message": "What is a function?",
        "api_key": "your-gemini-api-key"
    }
)

print(response.json())
```

## 🔐 Getting a Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the key and use it in your requests

## 🌐 Connecting to Frontend

Your Next.js frontend should make requests to:

```javascript
const response = await fetch("http://localhost:8000/api/chat", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    message: userMessage,
    api_key: userApiKey,
  }),
});

const data = await response.json();
console.log(data.response);
```

## 📁 Project Structure

```
codementor-backend/
├── app/
│   ├── __init__.py          # Package initialization
│   ├── main.py              # FastAPI app and CORS config
│   ├── config.py            # Settings and environment variables
│   ├── database.py          # Database configuration
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── routes.py            # API endpoints
│   └── gemini_service.py    # Google Gemini AI integration
├── tests/                   # Unit tests (coming soon)
├── .env                     # Environment variables (create this)
├── .env.example             # Example environment file
├── requirements.txt         # Python dependencies
├── run.py                   # Server run script
└── README.md               # This file
```

## 🔧 Development

### Adding New Endpoints

1. Add route function in `app/routes.py`
2. Create Pydantic schemas in `app/schemas.py` if needed
3. Update database models in `app/models.py` if needed
4. Test the endpoint

### Database Migrations

Currently using SQLite with auto-migration. For production:

1. Upgrade to PostgreSQL
2. Use Alembic for migrations
3. Add encryption for API keys

## 🚨 Important Notes

### Security in Production

⚠️ **Before deploying to production:**

1. **Encrypt API Keys**: Use encryption (e.g., `cryptography` library) to store user API keys
2. **Add Authentication**: Implement JWT tokens or OAuth for user authentication
3. **Use PostgreSQL**: Replace SQLite with PostgreSQL for production
4. **Environment Variables**: Never commit `.env` file to version control
5. **HTTPS Only**: Use HTTPS in production
6. **Rate Limiting**: Add rate limiting to prevent abuse
7. **Input Validation**: Already implemented with Pydantic

### API Key Security

- Users provide their own Gemini API keys
- Keys should be encrypted before storing in database
- Never expose API keys in logs or responses

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Find and kill process using port 8000
# On macOS/Linux:
lsof -ti:8000 | xargs kill -9

# On Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Module Not Found Error
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Database Errors
```bash
# Delete and recreate database
rm codementor.db
python run.py
```

## 📈 Future Enhancements

- [ ] User authentication with JWT
- [ ] Conversation persistence
- [ ] Quiz generation
- [ ] Progress tracking
- [ ] Code execution sandbox
- [ ] Multiple AI model support
- [ ] WebSocket for real-time chat
- [ ] PostgreSQL for production
- [ ] Docker containerization
- [ ] API key encryption

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

MIT License - Feel free to use for learning!

## 💬 Support

For questions or issues:
- Check the documentation
- Review the API docs at `/docs`
- Check the code comments

---

**Happy Coding! 🎓✨**

Made with ❤️ for students learning to code
