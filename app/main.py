from fastapi import FastAPI
from typing import Dict

app = FastAPI(
    # docs_url=None,  # Disable docs (Swagger UI)
    # redoc_url=None,  # Disable redoc
    #     openapi_url=None
)


@app.get("/")
async def welcome_to() -> Dict:
    return {"message": "Welcome to FastAPI!"}


@app.get("/welcome/{user}")
async def welcome_user(user: str) -> Dict:gi
    return {"user": f"Welcome to FastAPI app, {user}!"}
