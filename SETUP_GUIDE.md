# 🚀 CodeMentor Backend - Complete Setup Guide

This guide will walk you through setting up the Python backend for CodeMentor step by step.

## 📋 What You'll Need

1. **Python 3.9+** installed on your computer
2. **pip** (comes with Python)
3. **Terminal/Command Prompt**
4. **Google Gemini API Key** (we'll get this together)

## 🎯 Step-by-Step Setup

### Step 1: Check Python Installation

Open your terminal and run:

```bash
python --version
# or try
python3 --version
```

You should see something like `Python 3.9.0` or higher. If not, download Python from [python.org](https://www.python.org/downloads/)

### Step 2: Navigate to Backend Folder

```bash
cd /path/to/your/project/codementor-backend
```

### Step 3: Create Virtual Environment

**Why?** This keeps your project dependencies separate from other Python projects.

**On macOS/Linux:**
```bash
python3 -m venv venv
```

**On Windows:**
```bash
python -m venv venv
```

You should see a new `venv` folder created.

### Step 4: Activate Virtual Environment

**On macOS/Linux:**
```bash
source venv/bin/activate
```

**On Windows (Command Prompt):**
```bash
venv\Scripts\activate
```

**On Windows (PowerShell):**
```bash
venv\Scripts\Activate.ps1
```

✅ **Success!** You should see `(venv)` at the start of your terminal line.

### Step 5: Install Dependencies

Now install all the required Python packages:

```bash
pip install -r requirements.txt
```

This might take a few minutes. You'll see packages being downloaded and installed.

### Step 6: Get Your Gemini API Key

1. **Go to Google AI Studio**: https://makersuite.google.com/app/apikey
2. **Sign in** with your Google account
3. Click **"Create API Key"** or **"Get API Key"**
4. **Copy the key** - it looks like: `AIzaSyC...` (keep this safe!)

### Step 7: Create Environment File

**Copy the example file:**

```bash
cp .env.example .env
```

**On Windows (if `cp` doesn't work):**
```bash
copy .env.example .env
```

**Edit the .env file** (use any text editor):

```env
# Backend Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=True

# CORS Origins (your Next.js frontend)
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000

# Database (SQLite for development)
DATABASE_URL=sqlite:///./codementor.db

# Your Gemini API Key (for testing)
DEFAULT_GEMINI_API_KEY=AIzaSyC_YOUR_ACTUAL_KEY_HERE

# Security (generate a random string)
SECRET_KEY=your-secret-key-here
```

**To generate a secure SECRET_KEY:**

```bash
# On macOS/Linux:
openssl rand -hex 32

# On Windows (PowerShell):
python -c "import secrets; print(secrets.token_hex(32))"
```

Copy the output and paste it as your `SECRET_KEY`.

### Step 8: Run the Server! 🎉

```bash
python run.py
```

You should see:

```
🎓 Starting CodeMentor Backend Server...
📡 Server will run on: http://0.0.0.0:8000
📚 API Documentation: http://0.0.0.0:8000/docs

Press CTRL+C to stop the server

INFO:     Started server process [12345]
INFO:     Waiting for application startup.
🚀 Starting CodeMentor Backend...
📊 Initializing database at: sqlite:///./codementor.db
✅ Database initialized!
🌐 CORS enabled for: ['http://localhost:3000', 'http://127.0.0.1:3000']
🎯 Server running on: http://0.0.0.0:8000

💡 CodeMentor API is ready to help students learn coding!

INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 9: Test the API

**Open your browser and go to:**
http://localhost:8000/docs

You'll see the **Swagger UI** - an interactive API documentation where you can test all endpoints!

**Or test with cURL:**

```bash
curl http://localhost:8000/
```

You should get a JSON response!

## ✅ Verification Checklist

- [ ] Python 3.9+ is installed
- [ ] Virtual environment is created and activated (you see `(venv)`)
- [ ] All dependencies are installed (`pip install -r requirements.txt` successful)
- [ ] `.env` file is created with your Gemini API key
- [ ] Server starts without errors (`python run.py`)
- [ ] API documentation is accessible at http://localhost:8000/docs
- [ ] Test endpoint works (`curl http://localhost:8000/`)

## 🧪 Testing the Chat Endpoint

### Using Swagger UI (Easiest)

1. Go to http://localhost:8000/docs
2. Find the **POST /api/chat** endpoint
3. Click "Try it out"
4. Fill in the request body:
```json
{
  "message": "What is a variable?",
  "api_key": "your-gemini-api-key-here"
}
```
5. Click "Execute"
6. See the AI response!

### Using cURL

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What is a loop?",
    "api_key": "your-gemini-api-key-here"
  }'
```

### Using Python

Create a test file `test_api.py`:

```python
import requests

response = requests.post(
    "http://localhost:8000/api/chat",
    json={
        "message": "Explain functions with a real-world example",
        "api_key": "your-gemini-api-key-here"
    }
)

print(response.json()['response'])
```

Run it:
```bash
python test_api.py
```

## 🔗 Connecting to Your Frontend

Update your Next.js `.env.local`:

```env
BACKEND_API_URL=http://localhost:8000
```

The frontend API routes in `/api/chat/route.ts` will now connect to your Python backend!

## 🐛 Common Issues & Solutions

### Issue 1: "python: command not found"
**Solution:** Try `python3` instead of `python`

### Issue 2: "pip: command not found"
**Solution:** Try `pip3` instead of `pip`

### Issue 3: Port 8000 already in use
**Solution:** 
```bash
# Kill the process using port 8000
# On macOS/Linux:
lsof -ti:8000 | xargs kill -9

# On Windows:
netstat -ano | findstr :8000
# Note the PID, then:
taskkill /PID <PID> /F
```

### Issue 4: Virtual environment not activating (Windows PowerShell)
**Solution:** Run PowerShell as Administrator and execute:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue 5: "No module named 'app'"
**Solution:** Make sure you're running from the `codementor-backend` directory and venv is activated.

### Issue 6: Database errors
**Solution:** Delete the database and restart:
```bash
rm codementor.db  # On Windows: del codementor.db
python run.py
```

## 🎓 Next Steps

1. **Keep the backend running** in one terminal
2. **Start your Next.js frontend** in another terminal:
   ```bash
   cd ../coding-tutor
   npm run dev
   ```
3. **Test the integration**:
   - Go to http://localhost:3000
   - Sign in with Google
   - Go to Profile and add your Gemini API key
   - Start chatting!

## 📚 Understanding the Code

### File Structure
```
app/
├── main.py           → FastAPI app setup, CORS, startup
├── config.py         → Environment variables and settings
├── database.py       → Database connection and session
├── models.py         → Database tables (User, Conversation, Message)
├── schemas.py        → Request/Response data validation
├── routes.py         → API endpoints (chat, user, history)
└── gemini_service.py → Google Gemini AI integration
```

### How it Works

1. **User sends message** → Next.js frontend
2. **Frontend calls** → `/api/chat` (Next.js API route)
3. **Next.js forwards** → Python backend at `http://localhost:8000/api/chat`
4. **Backend validates** → Request with Pydantic schemas
5. **Gemini AI processes** → Using user's API key
6. **Response generated** → With educational, beginner-friendly content
7. **Saved to database** → Conversation history (optional)
8. **Response returned** → Back to user

## 🔒 Security Notes

For production deployment:

1. **Never commit `.env`** - it's in `.gitignore`
2. **Encrypt API keys** in the database
3. **Use HTTPS** in production
4. **Add rate limiting**
5. **Implement proper authentication**
6. **Use PostgreSQL** instead of SQLite

## 🎉 Success!

If you've reached this point, you have:
- ✅ A running Python backend with FastAPI
- ✅ Google Gemini AI integration
- ✅ Database for storing conversations
- ✅ RESTful API endpoints
- ✅ CORS configured for your frontend
- ✅ Interactive API documentation

**You're ready to build an amazing learning platform! 🚀**

---

Need help? Check the README.md or review the code comments!
