from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
import json

from agent import agent
from memory.session import session_manager
from memory.history import chat_history
from schemas.request import ChatRequest
from schemas.response import ChatResponse


router = APIRouter()


# ---------------------------------------------------------
# Normal Chat
# ---------------------------------------------------------

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    # Get existing session or create a new one
    session_id = session_manager.get_or_create(request.session_id)

    # Save user message
    chat_history.add_user_message(
        session_id,
        request.message
    )

    # Get previous history
    messages = chat_history.get_messages(session_id)

    # Invoke agent
    response = agent.invoke(
        {
            "messages": messages
        }
    )

    ai_message = response["messages"][-1].content

    # Save AI response
    chat_history.add_ai_message(
        session_id,
        ai_message
    )

    return ChatResponse(
        success=True,
        session_id=session_id,
        response=ai_message
    )


# ---------------------------------------------------------
# Streaming Chat
# ---------------------------------------------------------

@router.post("/chat/stream")
async def chat_stream(request: ChatRequest):

    async def event_generator():

        session_id = session_manager.get_or_create(request.session_id)

        chat_history.add_user_message(
            session_id,
            request.message
        )

        messages = chat_history.get_messages(
            session_id
        )

        ai_response = ""

        try:
            async for event in agent.astream_events(
                {
                    "messages": messages
                },
                version="v2"
            ):
                if event["event"] == "on_chat_model_stream":
                    chunk = event["data"]["chunk"]
                    if chunk.content:
                        content_str = chunk.content if isinstance(chunk.content, str) else str(chunk.content)
                        ai_response += content_str
                        yield content_str

            # Save full AI response to history
            if ai_response:
                chat_history.add_ai_message(
                    session_id,
                    ai_response
                )

        except Exception as e:
            yield f"\n[Error: {str(e)}]"

    return StreamingResponse(
        event_generator(),
        media_type="text/plain"
    )


# ---------------------------------------------------------
# Get History
# ---------------------------------------------------------

@router.get("/history/{session_id}")
async def get_history(session_id: str):

    if not session_manager.exists(session_id):
        raise HTTPException(
            status_code=404,
            detail="Session not found."
        )

    messages = chat_history.get_messages(session_id)

    return {
        "session_id": session_id,
        "messages": messages
    }


# ---------------------------------------------------------
# Clear History
# ---------------------------------------------------------

@router.delete("/history/{session_id}")
async def clear_history(session_id: str):

    chat_history.clear(session_id)

    session_manager.delete(session_id)

    return {
        "success": True
    }