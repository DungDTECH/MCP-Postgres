"""
Pydantic schemas for request/response models
"""
from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    """Request schema for query endpoint"""
    question: str = Field(..., description="Câu hỏi để query database", min_length=1)
    
    class Config:
        json_schema_extra = {
            "example": {
                "question": "Có bao nhiêu người dùng trong hệ thống?"
            }
        }


class QueryResponse(BaseModel):
    """Response schema for query endpoint"""
    question: str = Field(..., description="Câu hỏi gốc")
    answer: str = Field(..., description="Câu trả lời từ database")
    
    class Config:
        json_schema_extra = {
            "example": {
                "question": "Có bao nhiêu người dùng trong hệ thống?",
                "answer": "Có 150 người dùng trong hệ thống."
            }
        }
