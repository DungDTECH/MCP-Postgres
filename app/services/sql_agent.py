"""
Service layer for SQL agent operations
"""
from langchain_community.agent_toolkits import create_sql_agent
from langchain_community.utilities import SQLDatabase
from app.models.schemas import QueryResponse
from app.core.config import get_settings
import os

# Try different imports for compatibility
try:
    from langchain_openai import ChatOpenAI
except ImportError:
    from langchain.chat_models import ChatOpenAI

settings = get_settings()


class SQLAgentService:
    """Service for handling SQL agent queries"""

    
    def __init__(self):
        """Initialize SQL Agent Service with database connection from environment"""
        if not settings.DATABASE_URI:
            raise ValueError("DATABASE_URI chưa được cấu hình")
        
        try:
            self.db = SQLDatabase.from_uri(settings.DATABASE_URI)
        except Exception as e:
            raise Exception(f"Lỗi khi kết nối database: {str(e)}")
    
    def query(self, question: str) -> QueryResponse:
        """
        Execute a query using the SQL agent
        
        Args:
            question: The question to query the database with
            
        Returns:
            QueryResponse with answer and original question
        """
        if not settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY chưa được cấu hình")
        
        try:
            # Initialize ChatOpenAI - api_key will be read from OPENAI_API_KEY env var
            import os
            os.environ["OPENAI_API_KEY"] = settings.OPENAI_API_KEY
            
            llm = ChatOpenAI(
                model="gpt-4o-mini",
                temperature=0
            )
            
            agent_executor = create_sql_agent(
                llm=llm,
                db=self.db,
                agent_type="openai-tools",
                verbose=False,
                handle_parsing_errors=True
            )
            
            # Execute query
            result = agent_executor.invoke({"input": question})
            answer = result.get("output", str(result))
            
            return QueryResponse(
                answer=answer,
                question=question
            )
            
        except TimeoutError:
            raise TimeoutError("Query execution timeout")
        except Exception as e:
            raise Exception(f"Error executing query: {str(e)}")
