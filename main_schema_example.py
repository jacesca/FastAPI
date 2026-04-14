"""Source: https://fastapi.tiangolo.com/tutorial/schema-extra-example/"""
from contextlib import asynccontextmanager
from typing import Union
from fastapi import FastAPI, Body
from typing_extensions import Annotated
from pydantic import BaseModel, Field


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
class ItemA(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

    class Config:
        json_schema_extra = {
            "examples": [
                {
                    "name": "Foo",
                    "description": "A very nice Item",
                    "price": 35.4,
                    "tax": 3.2,
                }
            ]
        }


# Field additional arguments
class ItemB(BaseModel):
    name: str = Field(examples=["Bar"])
    description: Union[str, None] = Field(default=None,
                                          examples=["A very nice Bar"])
    price: float = Field(examples=[75.4])
    tax: Union[float, None] = Field(default=None, examples=[9.2])


# Examples defined in the body request
class ItemC(BaseModel):
    name: str
    description: Union[str, None] = None
    price: float
    tax: Union[float, None] = None


# When using any of: # Path(), Query(), Header(), Cookie(), Body(), Form(),
# File(), you can also declare a group of examples with additional information
# that will be added to their JSON Schemas inside of OpenAPI.
#####################################################################
# Extra JSON Schema data in Pydantic models
#####################################################################
@app.put("/itemsa/{itema_id}")
async def update_itema(itema_id: int, itema: ItemA):
    results = {"itema_id": itema_id, "itema": itema}
    return results


#####################################################################
# Field additional arguments
#####################################################################
@app.put("/itemsb/{itemb_id}")
async def update_itemb(itemb_id: int, itemb: ItemB):
    results = {"itemb_id": itemb_id, "itemb": itemb}
    return results


#####################################################################
# Body with examples
#####################################################################
@app.put("/itemsc/{itemc_id}")
async def update_itemc(
    itemc_id: int,
    itemc: Annotated[
        ItemC,
        Body(
            examples=[
                {
                    "name": "Foo",
                    "description": "A very nice Itemc",
                    "price": 35.4,
                    "tax": 3.2,
                }
            ],
        ),
    ],
):
    results = {"itemc_id": itemc_id, "itemc": itemc}
    return results


#####################################################################
# Body with multiple examples (do not work well in current version)
#####################################################################
@app.put("/itemsc_multi_examples/{itemc_id}")
async def update_itemc_multi(
    *,
    itemc_id: int,
    itemc: Annotated[
        ItemC,
        Body(
            # Will only show one example
            examples=[
                {
                    "name": "Foo",
                    "description": "A very nice Item",
                    "price": 35.4,
                    "tax": 3.2,
                },
                {
                    "name": "Bar",
                    "price": "35.4",
                },
                {
                    "name": "Baz",
                    "price": "thirty five point four",
                },
            ],
        ),
    ],
):
    results = {"itemc_id": itemc_id, "itemc": itemc}
    return results


#####################################################################
# Body with multiple examples (working in current version)
#####################################################################
@app.put("/itemsc_multi_examples2/{itemc_id}")
async def update_itemc_multi2(
    *,
    itemc_id: int,
    itemc: Annotated[
        ItemC,
        Body(
            # Will only show one example
            openapi_examples={
                "normal": {
                    "summary": "A normal example",
                    "description": "A **normal** item works correctly.",
                    "value": {
                        "name": "Foo",
                        "description": "A very nice Item",
                        "price": 35.4,
                        "tax": 3.2,
                    },
                },
                "converted": {
                    "summary": "An example with converted data",
                    "description": "FastAPI can convert price `strings` to actual `numbers` automatically",  # noqa
                    "value": {
                        "name": "Bar",
                        "price": "35.4",
                    },
                },
                "invalid": {
                    "summary": "Invalid data is rejected with an error",
                    "value": {
                        "name": "Baz",
                        "price": "thirty five point four",
                    },
                },
            },
        ),
    ],
):
    results = {"itemc_id": itemc_id, "itemc": itemc}
    return results


#####################################################################
# To execute the process
#   fastapi dev main_schema_example.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
