# SQL Agent API

API để query database sử dụng natural language thông qua SQL Agent với LangChain và OpenAI.

## 📋 Tính năng

- ✅ Query database bằng ngôn ngữ tự nhiên (tiếng Việt hoặc tiếng Anh)
- ✅ Tự động chuyển đổi câu hỏi thành SQL queries
- ✅ Hỗ trợ nhiều loại database (PostgreSQL, MySQL, SQLite, MS SQL Server)
- ✅ RESTful API với FastAPI
- ✅ Dockerized application
- ✅ API documentation tự động (Swagger UI)

## 🏗️ Kiến trúc

```
User Question → FastAPI → SQL Agent → SQL Query → Database → Response
```

## 📁 Cấu trúc project

```
test_sql_agent/
├── app/
│   ├── __init__.py
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py          # Configuration settings
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py         # Pydantic schemas
│   ├── routers/
│   │   ├── __init__.py
│   │   └── query.py           # Query endpoints
│   └── services/
│       ├── __init__.py
│       └── sql_agent.py       # SQL Agent logic
├── main.py                     # FastAPI app entry point
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Docker image definition
├── docker-compose.yml          # Docker compose configuration
├── env.example                 # Environment variables template
├── .dockerignore
├── .gitignore
└── README.md
```

## 🚀 Cài đặt và chạy

### Yêu cầu

- Docker và Docker Compose
- OpenAI API Key

### Bước 1: Clone repository

```bash
git clone <repository-url>
cd test_sql_agent
```

### Bước 2: Cấu hình environment variables

Copy file `env.example` thành `.env` và điền thông tin:

```bash
cp env.example .env
```

Sửa file `.env`:

```env
# OpenAI API Key (bắt buộc)
OPENAI_API_KEY=sk-your-openai-api-key-here

# Database URI (mặc định sử dụng PostgreSQL trong docker-compose)
DATABASE_URI=postgresql://postgres:postgres@postgres:5432/testdb

# PostgreSQL settings (nếu dùng container postgres)
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=testdb
```

### Bước 3: Chạy với Docker Compose

```bash
# Build và start containers
docker-compose up -d

# Xem logs
docker-compose logs -f

# Stop containers
docker-compose down
```

### Bước 4: Truy cập API

- API Documentation (Swagger UI): http://localhost:8000/docs
- Alternative Documentation (ReDoc): http://localhost:8000/redoc
- Health check: http://localhost:8000/health

## 📝 Sử dụng API

### POST /query - Query database

**Request:**

```bash
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Có bao nhiêu người dùng trong hệ thống?"
  }'
```

**Response:**

```json
{
  "question": "Có bao nhiêu người dùng trong hệ thống?",
  "answer": "Có 150 người dùng trong hệ thống."
}
```

### GET /query/health - Health check

```bash
curl http://localhost:8000/query/health
```

### GET /health - Application health

```bash
curl http://localhost:8000/health
```

## 🗄️ Cấu hình Database

### PostgreSQL (mặc định)

```env
DATABASE_URI=postgresql://user:password@host:port/database
```

### MySQL

```env
DATABASE_URI=mysql+pymysql://user:password@host:port/database
```

Thêm vào `requirements.txt`:
```
pymysql==1.1.0
```

### SQLite

```env
DATABASE_URI=sqlite:///./database.db
```

### MS SQL Server

```env
DATABASE_URI=mssql+pyodbc://user:password@host:port/database?driver=ODBC+Driver+17+for+SQL+Server
```

Thêm vào `requirements.txt`:
```
pyodbc==5.0.1
```

## 🧪 Testing

Bạn có thể test API bằng cách:

1. Truy cập Swagger UI tại http://localhost:8000/docs
2. Sử dụng curl như ví dụ trên
3. Sử dụng Postman hoặc các HTTP client khác

### Ví dụ câu hỏi:

- "Có bao nhiêu bản ghi trong bảng users?"
- "Liệt kê 5 sản phẩm có giá cao nhất"
- "Tổng doanh thu trong tháng này là bao nhiêu?"
- "Người dùng nào có nhiều đơn hàng nhất?"

## 🛠️ Development

### Chạy không dùng Docker

```bash
# Tạo virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# hoặc
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Chạy application
python main.py
```

### Hot reload

Docker compose đã được cấu hình với volume mapping, nên code changes sẽ tự động reload.

## 📊 Monitoring và Logs

```bash
# Xem logs của tất cả services
docker-compose logs -f

# Xem logs của API service
docker-compose logs -f sql-agent-api

# Xem logs của PostgreSQL
docker-compose logs -f postgres
```

## ⚠️ Lưu ý

- Đảm bảo OpenAI API key của bạn có đủ credits
- Database URI phải đúng format và có thể kết nối được
- Với production, nên cấu hình CORS cụ thể thay vì allow all
- Nên sử dụng secrets management cho sensitive data

## 🔐 Security

- Không commit file `.env` vào git
- Sử dụng strong passwords cho database
- Giới hạn CORS origins trong production
- Sử dụng HTTPS trong production
- Rate limiting cho API endpoints

## 📦 Dependencies chính

- **FastAPI**: Web framework
- **LangChain**: Framework cho LLM applications
- **OpenAI**: LLM provider
- **SQLAlchemy**: SQL toolkit
- **Uvicorn**: ASGI server
- **Pydantic**: Data validation

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

MIT License

## 💬 Support

Nếu có vấn đề, vui lòng tạo issue trên GitHub repository.
