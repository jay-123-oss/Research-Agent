import uuid
from datetime import datetime


class SessionManager:
    def __init__(self):
        self.sessions = {}

    def create_session(self, session_id: str = None) -> str:
        if not session_id:
            session_id = str(uuid.uuid4())

        self.sessions[session_id] = {
            "created_at": datetime.utcnow(),
            "last_active": datetime.utcnow(),
        }

        return session_id

    def get_or_create(self, session_id: str = None) -> str:
        if session_id and self.exists(session_id):
            self.touch(session_id)
            return session_id
        return self.create_session(session_id)

    def exists(self, session_id: str) -> bool:
        return session_id in self.sessions

    def touch(self, session_id: str):
        if session_id in self.sessions:
            self.sessions[session_id]["last_active"] = datetime.utcnow()

    def delete(self, session_id: str):
        self.sessions.pop(session_id, None)

    def get_all_sessions(self):
        return list(self.sessions.keys())


session_manager = SessionManager()