from typing import Annotated, Dict

from fastapi import FastAPI, Path, Query


app = FastAPI(
    # docs_url=None,  # Disable docs (Swagger UI)
    # redoc_url=None,  # Disable redoc
    # openapi_url=None
)


@app.get("/")
async def welcome_to() -> Dict:
    return {"message": "Welcome to FastAPI!"}


@app.get("/welcome/{name}")
async def welcome_user(name: str) -> Dict:
    return {"user": f"Welcome to FastAPI app, {name}!"}


@app.get("/welcome/{first_name}/{last_name}")
async def welcome_user_full_name(first_name: str, last_name: str) -> Dict:
    return {"user": f" Welcome to FastAPI app, {first_name} {last_name}"}


@app.get("/order/{order_id}")
async def order(order_id: int) -> Dict:
    return {"id": order_id}


@app.get("/user/profile")
async def profile() -> Dict:
    return {"profile": "View profile user"}


@app.get("/user/{user_name}")
async def user(user_name: str) -> Dict:
    return {"user": f"{user_name}"}


@app.get("/user/profile/{username}")
async def login(
    username: Annotated[str, Path(min_length=3, max_length=15, description="Enter your username", example="Maksim")],
    age: Annotated[int | None, Query(ge=0, le=100, description="Enter your age")] = None,
) -> dict:
    return {"user": username, "age": age}


@app.get("/employee/{name}/company/{company}")
async def get_employee(name: str, department: str, company: str) -> dict:
    return {"employee": name, "Company": company, "Department": department}


@app.get("/products/{product_id}")
async def detail_view(product_id: int) -> dict:
    return {"product": f"Stock number {product_id}"}
