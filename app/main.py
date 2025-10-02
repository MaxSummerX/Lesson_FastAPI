from typing import Annotated

from fastapi import FastAPI, Path, Query


app = FastAPI(
    # docs_url=None,  # Disable docs (Swagger UI)
    # redoc_url=None,  # Disable redoc
    # openapi_url=None
)

profiles_dict = {
    "alex": {"name": "Alex", "age": 33, "phone": "+11111111111", "email": "alex@my-site.com"},
    "john": {"name": "John", "age": 25, "phone": "+10000000000", "email": "john@my-site.com"},
}


@app.get("/")
async def welcome_to() -> dict:
    return {"message": "Welcome to FastAPI!"}


@app.get("/welcome/{name}")
async def welcome_user(name: str) -> dict:
    return {"user": f"Welcome to FastAPI app, {name}!"}


@app.get("/welcome/{first_name}/{last_name}")
async def welcome_user_full_name(first_name: str, last_name: str) -> dict:
    return {"user": f" Welcome to FastAPI app, {first_name} {last_name}"}


@app.get("/order/{order_id}")
async def order(order_id: int) -> dict:
    return {"id": order_id}


@app.get("/user/profile")
async def profile() -> dict:
    return {"profile": "View profile user"}


@app.get("/user/{user_name}")
async def user(user_name: str) -> dict:
    return {"user": f"{user_name}"}


@app.get("/user/profile/{username}")
async def login(
    username: Annotated[
        str, Path(min_length=3, max_length=15, pattern="^M|s$", description="Enter your username", example="Maksim")
    ],
    age: Annotated[int | None, Query(ge=0, le=100, description="Enter your age")] = None,
) -> dict:
    return {"user": username, "age": age}


@app.get("/user")
async def search(
    people: Annotated[
        list[str], Query(min_length=1, max_length=5, description="list of user names", example=["Tom", "Sam"])
    ],
) -> dict:
    return {"user": people}


@app.get("/employee/{name}/company/{company}")
async def get_employee(name: str, department: str, company: str) -> dict:
    return {"employee": name, "Company": company, "Department": department}


@app.get("/products/{product_id}")
async def detail_view(product_id: int) -> dict:
    return {"product": f"Stock number {product_id}"}


@app.get("/users/{name}")
async def get_user(name: Annotated[str, Path(min_length=4, max_length=20, description="Enter your name")]) -> dict:
    return {"user_name": name}


@app.get("/category/{category_id}/products")
async def category(category_id: Annotated[int, Path(gt=0, description="Category ID")], page: int) -> dict:
    return {"category_id": category_id, "page": page}


@app.get("/users")
async def retrieve_user_profile(
    username: Annotated[str, Query(min_length=2, max_length=50, description="Имя пользователя")],
) -> dict:
    return profiles_dict.get(username.lower(), {"message": f"Пользователь {username} не найден."})
