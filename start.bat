@echo off
REM Script để start SQL Agent API trên Windows

echo Starting SQL Agent API...

REM Check if .env exists
if not exist .env (
    echo File .env khong ton tai!
    echo Copy tu env.example...
    copy env.example .env
    echo Da tao file .env
    echo Vui long cap nhat OPENAI_API_KEY trong file .env
    echo.
)

REM Check if Docker is running
docker info >nul 2>&1
if errorlevel 1 (
    echo Docker khong chay. Vui long start Docker Desktop!
    exit /b 1
)

echo Building and starting containers...
docker-compose up -d --build

echo.
echo Doi services khoi dong...
timeout /t 10 /nobreak >nul

echo.
echo SQL Agent API dang chay!
echo.
echo URLs:
echo    - API Docs: http://localhost:8000/docs
echo    - ReDoc: http://localhost:8000/redoc
echo    - Health: http://localhost:8000/health
echo.
echo Xem logs:
echo    docker-compose logs -f
echo.
echo Dung services:
echo    docker-compose down
echo.

pause
