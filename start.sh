#!/bin/bash

# Script để start SQL Agent API

echo "🚀 Starting SQL Agent API..."

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  File .env không tồn tại!"
    echo "📋 Copy từ env.example..."
    cp env.example .env
    echo "✅ Đã tạo file .env"
    echo "⚠️  Vui lòng cập nhật OPENAI_API_KEY trong file .env"
    echo ""
fi

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker không chạy. Vui lòng start Docker Desktop!"
    exit 1
fi

echo "🐳 Building and starting containers..."
docker-compose up -d --build

echo ""
echo "⏳ Đợi services khởi động..."
sleep 10

echo ""
echo "✅ SQL Agent API đang chạy!"
echo ""
echo "📍 URLs:"
echo "   - API Docs: http://localhost:8000/docs"
echo "   - ReDoc: http://localhost:8000/redoc"
echo "   - Health: http://localhost:8000/health"
echo ""
echo "📊 Xem logs:"
echo "   docker-compose logs -f"
echo ""
echo "🛑 Dừng services:"
echo "   docker-compose down"
echo ""
