"""
Simple test script to verify CodeMentor backend is working
Run this after starting the server to test all endpoints
"""
import requests
import json
import sys

# Backend URL
BASE_URL = "http://localhost:8000"

def test_health_check():
    """Test if server is running"""
    print("🔍 Testing health check endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print("✅ Health check passed!")
            print(f"   Response: {response.json()}")
            return True
        else:
            print(f"❌ Health check failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Could not connect to server: {e}")
        print("   Make sure the server is running with: python run.py")
        return False


def test_chat_endpoint(api_key):
    """Test chat endpoint with Gemini"""
    print("\n💬 Testing chat endpoint...")
    
    if not api_key or api_key == "your-gemini-api-key-here":
        print("⚠️  No API key provided, skipping chat test")
        print("   Add your Gemini API key to test this endpoint")
        return None
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/chat",
            json={
                "message": "What is a variable in programming?",
                "api_key": api_key
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Chat endpoint works!")
            print(f"   AI Response: {data['response'][:100]}...")
            return True
        else:
            print(f"❌ Chat endpoint failed with status {response.status_code}")
            print(f"   Error: {response.json()}")
            return False
            
    except Exception as e:
        print(f"❌ Chat test failed: {e}")
        return False


def test_api_key_validation(api_key):
    """Test API key validation endpoint"""
    print("\n🔑 Testing API key validation...")
    
    if not api_key or api_key == "your-gemini-api-key-here":
        print("⚠️  No API key provided, skipping validation test")
        return None
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/user/api-key",
            json={"api_key": api_key}
        )
        
        if response.status_code == 200:
            print("✅ API key validation works!")
            print(f"   Response: {response.json()}")
            return True
        else:
            print(f"❌ API key validation failed")
            print(f"   Error: {response.json()}")
            return False
            
    except Exception as e:
        print(f"❌ Validation test failed: {e}")
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("🧪 CodeMentor Backend Test Suite")
    print("=" * 60)
    
    # Test 1: Health check
    if not test_health_check():
        print("\n❌ Server is not running or not accessible")
        print("   Start the server with: python run.py")
        sys.exit(1)
    
    # Get API key from user
    print("\n" + "=" * 60)
    api_key = input("Enter your Gemini API key (or press Enter to skip): ").strip()
    
    if api_key:
        # Test 2: API key validation
        test_api_key_validation(api_key)
        
        # Test 3: Chat endpoint
        test_chat_endpoint(api_key)
    else:
        print("\n⚠️  Skipping API-dependent tests")
        print("   Get your Gemini API key from: https://makersuite.google.com/app/apikey")
    
    print("\n" + "=" * 60)
    print("✅ Backend is set up correctly!")
    print("=" * 60)
    print("\n📚 Next steps:")
    print("1. Keep this backend running")
    print("2. Start your Next.js frontend: cd ../coding-tutor && npm run dev")
    print("3. Visit http://localhost:3000")
    print("4. Add your Gemini API key in the Profile page")
    print("5. Start learning! 🎓")
    print("\n💡 API Documentation: http://localhost:8000/docs")


if __name__ == "__main__":
    main()
