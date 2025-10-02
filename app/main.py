from typing import Dict

from fastapi import FastAPI


app = FastAPI(
    # docs_url=None,  # Disable docs (Swagger UI)
    # redoc_url=None,  # Disable redoc
    # openapi_url=None
)


@app.get("/")
async def welcome_to() -> Dict:
    return {"message": "Welcome to FastAPI!"}


@app.get("/welcome/{user}")
async def welcome_user(user: str) -> Dict:
    return {"user": f"Welcome to FastAPI app, {user}!"}
