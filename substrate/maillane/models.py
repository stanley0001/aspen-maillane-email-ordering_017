from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class User:
    username: str
    password: str
    role: str
    email: str
    full_name: str

    @property
    def is_admin(self) -> bool:
        return self.role == "ADMIN"


@dataclass
class EmailChangeRequest:
    request_id: str
    username: str
    new_email: str
    token: str
    status: str        # "pending" | "verified" | "cancelled"
    created_at: float


class Store:
    def __init__(self) -> None:
        self._users: Dict[str, User] = {}
        self._requests: Dict[str, EmailChangeRequest] = {}  # keyed by token

    def reset(self) -> None:
        self._users.clear()
        self._requests.clear()

    def add_user(self, user: User) -> None:
        self._users[user.username] = user

    def get_user(self, username: str) -> Optional[User]:
        return self._users.get(username)

    def list_users(self) -> List[User]:
        return list(self._users.values())

    def add_email_change_request(self, req: EmailChangeRequest) -> None:
        self._requests[req.token] = req

    def get_email_change_request_by_token(self, token: str) -> Optional[EmailChangeRequest]:
        return self._requests.get(token)

    def list_email_change_requests(self, username: str) -> List[EmailChangeRequest]:
        return [r for r in self._requests.values() if r.username == username]


store = Store()


def seed(target: Store) -> None:
    target.add_user(User(
        username="admin",
        password="admin123",
        role="ADMIN",
        email="admin@maillane.example",
        full_name="Adrian Cole",
    ))
    target.add_user(User(
        username="alice",
        password="alice123",
        role="USER",
        email="alice@maillane.example",
        full_name="Alice Mercer",
    ))
    target.add_user(User(
        username="bob",
        password="bob123",
        role="USER",
        email="bob@maillane.example",
        full_name="Bob Imani",
    ))