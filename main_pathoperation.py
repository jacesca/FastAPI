"""Source:
https://fastapi.tiangolo.com/tutorial/path-operation-configuration/
"""
from typing import Set, Union
from enum import Enum

from contextlib import asynccontextmanager
from fastapi import FastAPI
from pydantic import BaseModel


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
class Tags(Enum):
    items = "Items"
    users = "Users"


class Item(BaseModel):
    name: str
    description: Union[str, None] = None
    price: float
    tax: Union[float, None] = None
    tags: Set[str] = set()


#####################################################################
# Tags
#####################################################################
# Tags are used to separate the endpoint in the docs page.
# @app.post("/items/", response_model=Item, tags=["Items"])
@app.post("/items/", response_model=Item, tags=[Tags.items])
async def create_item(item: Item):
    return item


# @app.get("/items/", tags=["Items"])
@app.get("/items/", response_model=Item, tags=[Tags.items])
async def read_items():
    return [{"name": "Foo", "price": 42}]


# @app.get("/users/", tags=["Users"])
@app.get("/users/", response_model=Item, tags=[Tags.users])
async def read_users():
    return [{"username": "johndoe"}]


#####################################################################
# Adding a summary and description
#####################################################################
@app.post(
    "/items_with_desc/",
    response_model=Item,
    tags=[Tags.items],
    summary="Create an item",
    description="Create an item with all the information, name, description, price, tax and a set of unique tags",  # noqa
)
async def create_item2(item: Item):
    return item


#####################################################################
# Description from docstring
#####################################################################
@app.post(
    "/items_docstring/",
    response_model=Item,
    tags=[Tags.items],
    summary="Create an item"
)
async def create_item3(item: Item):
    """
    Create an item with all the information:

    - **name**: each item must have a name
    - **description**: a long description
    - **price**: required
    - **tax**: if the item doesn't have tax, you can omit this
    - **tags**: a set of unique tag strings for this item
    """
    return item


#####################################################################
# Adding a response description
#####################################################################
@app.post(
    "/items_response_desc/",
    response_model=Item,
    tags=[Tags.items],
    summary="Create an item",
    response_description="The created item",  # Visible in the Responses section when 2XX  # noqa
)
async def create_item4(item: Item):
    """
    Create an item with all the information:

    - **name**: each item must have a name
    - **description**: a long description
    - **price**: required
    - **tax**: if the item doesn't have tax, you can omit this
    - **tags**: a set of unique tag strings for this item
    """
    return item


#####################################################################
# Deprecate a path operation
#####################################################################
@app.get("/elements/", tags=["Items"], deprecated=True)
async def read_elements():
    return [{"item_id": "Foo"}]


#####################################################################
# To execute the process
#   fastapi dev main_pathoperation.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
