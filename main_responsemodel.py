"""Source: https://fastapi.tiangolo.com/tutorial/response-model/
"""
from contextlib import asynccontextmanager
from typing import Union, List, Any

from fastapi import FastAPI, Response
from fastapi.responses import JSONResponse, RedirectResponse
from pydantic import BaseModel, EmailStr


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Actions to do before starting
    print('Starting....')
    yield
    # Actions to do after starting
    print('End')


app = FastAPI(lifespan=lifespan)


#####################################################################
# Data
#####################################################################
class Item(BaseModel):
    name: str
    description: Union[str, None] = None
    price: float
    tax: float = 10.5
    tags: List[str] = []


class UserOut(BaseModel):
    username: str
    email: EmailStr
    full_name: Union[str, None] = None


class UserIn(UserOut):
    password: str


items = {
    "foo": {"name": "Foo", "price": 50.2},
    "bar": {"name": "Bar", "description": "The bartenders", "price": 62, "tax": 20.2},    # noqa
    "baz": {"name": "Baz", "description": None, "price": 50.2, "tax": 10.5, "tags": []},  # noqa
}


#####################################################################
# Response Model - Return Type
#####################################################################
@app.post("/items/")
async def create_item(item: Item) -> Item:
    return item


@app.get("/items/")
async def read_items() -> List[Item]:
    return [
        Item(name="Portal Gun", price=42.0),
        Item(name="Plumbus", price=32.0),
    ]


#####################################################################
# Response Model - Priority
#####################################################################
# Don't do this in production! (pwd is returned)
@app.post("/user_in/")
async def create_user_in(user: UserIn) -> UserIn:
    return user


@app.post("/user_out/", response_model=UserOut)
async def create_user_out(user: UserIn) -> Any:
    return user


# Without response_model=UserOut
@app.post("/user_out2/")
async def create_user_out2(user: UserIn) -> UserOut:
    return user


#####################################################################
# Other Return Type Annotations
#####################################################################
# Works in postman
@app.get("/portal")
async def get_portal(teleport: bool = False) -> Response:
    if teleport:
        return RedirectResponse(url="https://www.youtube.com/watch?v=dQw4w9WgXcQ")     # noqa
    return JSONResponse(content={"message": "Here's your interdimensional portal."})   # noqa


# More specific
@app.get("/teleport")
async def get_teleport() -> RedirectResponse:
    return RedirectResponse(url="https://www.youtube.com/watch?v=dQw4w9WgXcQ")


# With response we can not return a dict, this is the workaround
@app.get("/portal2", response_model=None)
async def get_portal2(teleport: bool = False) -> Union[Response, dict]:
    if teleport:
        return RedirectResponse(url="https://www.youtube.com/watch?v=dQw4w9WgXcQ")  # noqa
    return {"message": "Here's your interdimensional portal."}


#####################################################################
# Response Model encoding parameters
#####################################################################
# query parameter example: foo
@app.get("/items_encoded/{item_id}", response_model=Item,
         response_model_exclude_unset=True)  # Only fields with assigned values are returned.  # noqa
async def read_item_encoded(item_id: str):
    return items[item_id]


@app.get("/items_encoded2/{item_id}", response_model=Item,
         response_model_exclude_unset=False)  # Default values are included
async def read_item_encoded2(item_id: str):
    return items[item_id]


#####################################################################
# response_model_include and response_model_exclude
#####################################################################
@app.get("/items/{item_id}/name",
         response_model=Item,
         response_model_include={"name", "description"})
async def read_item_name(item_id: str):
    return items[item_id]


@app.get("/items/{item_id}/public",
         response_model=Item,
         response_model_exclude={"tax"})
async def read_item_public_data(item_id: str):
    return items[item_id]


#####################################################################
# To execute the process
#   fastapi dev main_responsemodel.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
