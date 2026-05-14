from fastapi import FastAPI

from maillane import models
from maillane.routes.auth import router as auth_router
from maillane.routes.users import router as users_router
from maillane.routes.verify import router as verify_router

models.seed(models.store)

app = FastAPI(title="maillane")
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(verify_router)


@app.get("/healthz")
def healthcheck():
    return {"ok": True}