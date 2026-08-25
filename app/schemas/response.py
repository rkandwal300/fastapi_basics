from typing import Generic, Literal, Optional, TypeVar
from pydantic import BaseModel

T = TypeVar("T")

class AppResponse(BaseModel, Generic[T]):
    status: Literal["ok", "error"]
    message: str
    data: Optional[T] = None 
