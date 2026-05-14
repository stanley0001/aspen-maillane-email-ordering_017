from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from maillane import models

router = APIRouter(prefix="/verify", tags=["verify"])


class VerifyEmailBody(BaseModel):
    token: str


@router.post("/email")
def verify_email(body: VerifyEmailBody):
    req = models.store.get_email_change_request_by_token(body.token)
    if req is None or req.status != "pending":
        raise HTTPException(status_code=400, detail="Invalid or expired token")

    user = models.store.get_user(req.username)
    if user is None:
        raise HTTPException(status_code=400, detail="User not found")

    user.email = req.new_email
    req.status = "verified"
    return {"status": "verified", "email": user.email}