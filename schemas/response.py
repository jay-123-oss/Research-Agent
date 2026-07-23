from pydantic import BaseModel
from typing import Optional


class ChatResponse(BaseModel):
    """
    Normal chat response.
    """

    success: bool
    session_id: str
    response: str


class StreamResponse(BaseModel):
    """
    Streaming event.
    """

    event: str
    data: str


class ErrorResponse(BaseModel):
    """
    Error response.
    """

    success: bool = False
    error: str
    details: Optional[str] = None