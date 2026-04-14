"""Source:
https://fastapi.tiangolo.com/tutorial/path-operation-configuration/

There are some cases where you might need to convert a data type (like a
Pydantic model) to something compatible with JSON (like a dict, list, etc).
For example, if you need to store it in a database.
For that, FastAPI provides a jsonable_encoder() function.
"""
from datetime import datetime
from typing import Union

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
    title: str
    timestamp: datetime
    description: Union[str, None] = None


fake_db = {}


#####################################################################
# JSON Compatible Encoder
#####################################################################
@app.put("/items/{id}")
def update_item(id: str, item: Item):
    json_compatible_item_data = jsonable_encoder(item)
    fake_db[id] = json_compatible_item_data
    return fake_db


#####################################################################
# To execute the process
#   fastapi dev main_jsonencoder.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
