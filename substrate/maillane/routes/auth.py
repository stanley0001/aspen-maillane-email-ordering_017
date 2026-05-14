from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from maillane import auth, models

router = APIRouter(prefix="/auth", tags=["auth"])


class LoginRequest(BaseModel):
    username: str
    password: str


@router.post("/login")
def login(body: LoginRequest):
    token = auth.login(body.username, body.password)
    if token is None:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    user = models.store.get_user(body.username)
    return {"token": token, "role": user.role}