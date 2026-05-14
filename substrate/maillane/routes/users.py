import time
import uuid

from fastapi import APIRouter, Depends, Header, HTTPException
from pydantic import BaseModel

from maillane import auth, models

router = APIRouter(prefix="/users", tags=["users"])


def _current_user(authorization: str = Header(default="")) -> models.User:
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    bearer = authorization[len("Bearer "):]
    username = auth.get_username(bearer)
    if username is None:
        raise HTTPException(status_code=401, detail="Invalid token")
    user = models.store.get_user(username)
    if user is None:
        raise HTTPException(status_code=401, detail="User not found")
    return user


@router.get("/me")
def get_profile(current: models.User = Depends(_current_user)):
    return {
        "username": current.username,
        "email": current.email,
        "full_name": current.full_name,
        "role": current.role,
    }


class EmailChangeBody(BaseModel):
    new_email: str


@router.post("/me/email-change")
def request_email_change(
    body: EmailChangeBody,
    current: models.User = Depends(_current_user),
):
    token = "tok-" + uuid.uuid4().hex[:20]
    req = models.EmailChangeRequest(
        request_id="ecr-" + uuid.uuid4().hex[:8],
        username=current.username,
        new_email=body.new_email,
        token=token,
        status="pending",
        created_at=time.monotonic(),
    )
    models.store.add_email_change_request(req)
    return {"request_id": req.request_id, "status": "pending", "token": token}