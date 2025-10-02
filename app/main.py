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


@app.get("/welcome/{first_name}/{last_name}")
async def welcome_user_full_name(first_name: str, last_name: str) -> Dict:
    return {"user": f" Welcome to FastAPI app, {first_name} {last_name}"}


@app.get("/order/{order_id}")
async def order(order_id: int) -> Dict:
    return {"id": order_id}
