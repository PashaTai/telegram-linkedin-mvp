from fastapi import FastAPI, Request

from app.storage import init_db
from app.telegram.webhook import router as telegram_router


app = FastAPI(title="Telegram to LinkedIn MVP")


@app.on_event("startup")
def startup() -> None:
    init_db()


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/linkedin/callback")
def linkedin_callback(request: Request) -> dict:
    params = dict(request.query_params)
    if "error" in params:
        return {
            "ok": False,
            "error": params.get("error"),
            "error_description": params.get("error_description"),
        }
    return {"ok": True, "code": params.get("code")}


app.include_router(telegram_router)

