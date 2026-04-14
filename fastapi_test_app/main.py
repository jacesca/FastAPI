"""
Source: https://fastapi.tiangolo.com/tutorial/testing/
"""
from contextlib import asynccontextmanager
from typing import Union
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from typing_extensions import Annotated


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Actions to do before starting
    print('Starting....')
    yield
    # Actions to do after starting
    print('End')


app = FastAPI(lifespan=lifespan)
fake_secret_token = "coneofsilence"

#####################################################################
# Data
#####################################################################
fake_db = {
    "foo": {"id": "foo", "title": "Foo", "description": "There goes my hero"},
    "bar": {"id": "bar", "title": "Bar", "description": "The bartenders"},
}


class Item(BaseModel):
    id: str
    title: str
    description: Union[str, None] = None


#####################################################################
# Endpoints
#####################################################################
@app.get("/")
async def home():
    return {"msg": "Hello World"}


@app.get("/items/{item_id}", response_model=Item)
async def read_item_by_id(item_id: str, x_token: Annotated[str, Header()]):
    """Other value than coneofsilence raise an error.
    Available ids: foo, bar
    """
    if x_token != fake_secret_token:
        raise HTTPException(status_code=400, detail="Invalid X-Token header")
    if item_id not in fake_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return fake_db[item_id]


@app.post("/items/", response_model=Item)
async def create_item(item: Item, x_token: Annotated[str, Header()]):
    if x_token != fake_secret_token:
        raise HTTPException(status_code=400, detail="Invalid X-Token header")
    if item.id in fake_db:
        raise HTTPException(status_code=400, detail="Item already exists")
    fake_db[item.id] = item
    return item


#####################################################################
# To execute the process
#   fastapi dev fastapi_test_app\main.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
# To run the tests
#   pytest
# or
#   pytest fastapi_test_app\test_main.py
#####################################################################
