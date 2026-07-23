from typing import Optional

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """
    User chat request schema.
    """

    session_id: Optional[str] = Field(
        default=None,
        description="Existing session ID. Leave empty to create a new session."
    )

    message: str = Field(
        ...,
        min_length=1,
        max_length=5000,
        description="User message or query."
    )

    stream: bool = Field(
        default=True,
        description="Enable streaming response."
    )