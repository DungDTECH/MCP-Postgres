"""
Script để test SQL Agent API
"""
import requests
import json
import sys

# Configuration
API_URL = "http://localhost:8000"


def test_health():
    """Test health endpoint"""
    print("🔍 Testing health endpoint...")
    try:
        response = requests.get(f"{API_URL}/health")
        response.raise_for_status()
        print(f"✅ Health check passed: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Health check failed: {str(e)}")
        return False


def test_query_health():
    """Test query health endpoint"""
    print("\n🔍 Testing query health endpoint...")
    try:
        response = requests.get(f"{API_URL}/query/health")
        response.raise_for_status()
        print(f"✅ Query health check passed: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Query health check failed: {str(e)}")
        return False


def test_query(question: str):
    """Test query endpoint"""
    print(f"\n🔍 Testing query: '{question}'")
    try:
        response = requests.post(
            f"{API_URL}/query",
            json={"question": question},
            timeout=60
        )
        response.raise_for_status()
        result = response.json()
        print(f"✅ Query successful!")
        print(f"📝 Question: {result['question']}")
        print(f"💡 Answer: {result['answer']}")
        return True
    except Exception as e:
        print(f"❌ Query failed: {str(e)}")
        if hasattr(e, 'response') and e.response is not None:
            try:
                error_detail = e.response.json()
                print(f"   Detail: {json.dumps(error_detail, indent=2)}")
            except:
                print(f"   Response: {e.response.text}")
        return False


def main():
    """Run all tests"""
    print("🚀 SQL Agent API Test Suite")
    print("=" * 50)
    
    # Test health endpoints
    if not test_health():
        print("\n❌ API không khả dụng. Vui lòng kiểm tra:")
        print("   1. Docker containers đang chạy: docker-compose ps")
        print("   2. Logs: docker-compose logs -f")
        sys.exit(1)
    
    if not test_query_health():
        print("\n⚠️  SQL Agent service có vấn đề. Kiểm tra:")
        print("   1. DATABASE_URI trong .env")
        print("   2. OPENAI_API_KEY trong .env")
        print("   3. Logs: docker-compose logs -f sql-agent-api")
    
    # Test sample queries
    print("\n" + "=" * 50)
    print("📊 Testing sample queries...")
    print("=" * 50)
    
    sample_questions = [
        "Có bao nhiêu bảng trong database?",
        "Liệt kê tên các bảng trong database",
    ]
    
    for question in sample_questions:
        test_query(question)
    
    print("\n" + "=" * 50)
    print("✅ Test suite completed!")
    print("=" * 50)


if __name__ == "__main__":
    main()
