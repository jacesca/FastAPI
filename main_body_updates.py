"""Source:
https://fastapi.tiangolo.com/tutorial/path-operation-configuration/

There are some cases where you might need to convert a data type (like a
Pydantic model) to something compatible with JSON (like a dict, list, etc).
For example, if you need to store it in a database.
For that, FastAPI provides a jsonable_encoder() function.
"""
from typing import Union, List
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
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
class Item(BaseModel):
    name: Union[str, None] = None
    description: Union[str, None] = None
    price: Union[float, None] = None
    tax: float = 10.5
    tags: List[str] = []


items = {
    "foo": {"name": "foo", "price": 50.2},
    "bar": {"name": "bar", "description": "The bartenders",
            "price": 62, "tax": 20.2},
    "baz": {"name": "baz", "description": None, "price": 50.2,
            "tax": 10.5, "tags": []},
}


#####################################################################
# Update replacing with PUT
#####################################################################
@app.get("/items/")
async def read_item_all():
    return items


@app.get("/items/{item_id}", response_model=Item,
         response_model_exclude_unset=True)
async def read_item(item_id: str):
    return items[item_id]


@app.put("/items/{item_id}", response_model=Item)
async def update_item(item_id: str, item: Item):
    """Warning:
    Be aware that with this method if a field is not declared but it has
    default value, it will be added. So, please declare all fields with 0
    or empty strings.
    """
    update_item_encoded = jsonable_encoder(item)
    items[item_id] = update_item_encoded
    return update_item_encoded


#####################################################################
# Partial updates with PATCH
#####################################################################
@app.patch("/items/{item_id}", response_model=Item,
           response_model_exclude_unset=True)
async def patch_item(item_id: str, item: Item):
    stored_item_data = items[item_id]
    print('stored_item_data:', stored_item_data)
    stored_item_model = Item(**stored_item_data)
    print('stored_item_model:', stored_item_model)
    update_data = item.model_dump(exclude_unset=True)
    print('update_data:', update_data)
    updated_item = stored_item_model.model_copy(update=update_data)
    print('updated_item:', updated_item)
    items[item_id] = jsonable_encoder(updated_item)
    return updated_item


#####################################################################
# To execute the process
#   fastapi dev main_body_updates.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
