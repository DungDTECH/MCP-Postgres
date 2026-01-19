"""
Query router for SQL operations
"""
from fastapi import APIRouter, HTTPException, Body
from app.models.schemas import QueryRequest, QueryResponse
from app.services.sql_agent import SQLAgentService

router = APIRouter(
    prefix="/query",
    tags=["Query"]
)

# Initialize SQL Agent Service
sql_agent_service = SQLAgentService()


@router.post(
    "",
    response_model=QueryResponse,
    summary="Query database với natural language",
    description="Gửi câu hỏi bằng ngôn ngữ tự nhiên, SQL agent sẽ chuyển đổi thành câu SQL và trả về kết quả từ database"
)
async def query_database(request: QueryRequest = Body(...)):
    """
    Query database using natural language
    
    - **question**: Câu hỏi bằng ngôn ngữ tự nhiên về dữ liệu trong database
    
    Returns: Câu trả lời dựa trên dữ liệu từ database
    """
    try:
        result = sql_agent_service.query(request.question)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except TimeoutError as e:
        raise HTTPException(status_code=408, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get(
    "/health",
    summary="Health check",
    description="Kiểm tra trạng thái của SQL agent service"
)
async def health_check():
    """Check if the SQL agent service is healthy"""
    try:
        # Simple check to see if database connection is available
        if sql_agent_service.db:
            return {
                "status": "healthy",
                "message": "SQL Agent service đang hoạt động"
            }
        else:
            raise HTTPException(status_code=503, detail="Database connection not available")
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Service unavailable: {str(e)}")
