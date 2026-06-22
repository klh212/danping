from contextvars import ContextVar
from typing import Optional

current_user_id: ContextVar[Optional[int]] = ContextVar("current_user_id", default=None)

def set_uid(uid: int):
    return current_user_id.set(uid)

def get_uid() -> Optional[int]:
    return current_user_id.get()

def clear_uid():
    current_user_id.set(None)