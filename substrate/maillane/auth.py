from __future__ import annotations

import secrets
from typing import Dict, Optional

from . import models

_tokens: Dict[str, str] = {}  # bearer token -> username


def _clear_tokens() -> None:
    _tokens.clear()


def login(username: str, password: str) -> Optional[str]:
    user = models.store.get_user(username)
    if user is None or user.password != password:
        return None
    token = secrets.token_hex(16)
    _tokens[token] = username
    return token


def get_username(bearer: str) -> Optional[str]:
    return _tokens.get(bearer)