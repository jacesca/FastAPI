"""Source:
https://fastapi.tiangolo.com/tutorial/body-multiple-params/
https://fastapi.tiangolo.com/tutorial/body-fields/
https://fastapi.tiangolo.com/tutorial/body-nested-models/
"""
from contextlib import asynccontextmanager
from typing import Union, List, Set, Dict
from fastapi import FastAPI, Path, Body
from typing_extensions import Annotated
from pydantic import BaseModel, Field, HttpUrl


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
class Image(BaseModel):
    url: HttpUrl
    name: str


class Product(BaseModel):
    name: str
    # description: Union[str, None] = None
    description: Union[str, None] = Field(
        default=None, title="The description of the item", max_length=300
    )
    # price: float
    price: float = Field(ge=0, description="Price must be >= than zero")
    tax: Union[float, None] = None


class User(BaseModel):
    username: str
    full_name: Union[str, None] = None


class Item(BaseModel):
    name: str
    description: Union[str, None] = None
    price: float
    tax: Union[float, None] = None
    tags1: list = []  # Only declare list type
    tags2: List[str] = []  # Declare list of strings
    # Declare set of strings, even if you receive a requestwith duplicate
    # data, it will be converted to a set of unique items.
    tags3: Set[str] = set()
    image1: Union[Image, None] = None
    image2: Union[List[Image], None] = None


class Offer(BaseModel):
    name: str
    description: Union[str, None] = None
    price: float
    items: List[Item]


#####################################################################
# Body Parameter
#####################################################################
@app.put("/products_update_body/{product_id}")
async def update_products_body(
    product_id: Annotated[int, Path(title="The ID of the product to get",
                                    ge=0, le=1000)],
    q: Union[str, None] = None,
    product: Product = None,
):
    """Expected body like:
    {
        "name": "Foo",
        "description": "The pretender",
        "price": 42.0,
        "tax": 3.2
    }
    """
    results = {"product_id": product_id}
    if q:
        results.update({"q": q})
    if product:
        results.update({"product": product})
    return results


#####################################################################
# Embed a single body parameter
#####################################################################
# if you want it to expect a JSON with a key product and inside of it the model
# contents
@app.put("/products_update_embeded/{product_id}")
async def update_product(product_id: int,
                         product: Annotated[Product, Body(embed=True)]):
    """Expected body like:
    {
        "product": {
            "name": "Foo",
            "description": "The pretender",
            "price": 42.0,
            "tax": 3.2
        }
    }
    """
    results = {"product_id": product_id, "product": product}
    return results


#####################################################################
# Multiple body parameters
#####################################################################
@app.put("/products_update_multi/{product_id}")
async def update_product_multi(product_id: int,
                               product: Product,
                               user: User):
    """Expected body like:
    {
        "product": {
            "name": "Foo",
            "description": "The pretender",
            "price": 42.0,
            "tax": 3.2
        },
        "user": {
            "username": "dave",
            "full_name": "Dave Grohl"
        }
    }
    """
    results = {"product_id": product_id, "product": product, "user": user}
    return results


#####################################################################
# Singular values in body
#####################################################################
@app.put("/products_update_singular/{product_id}")
async def update_product_singular(
    product_id: int, product: Product,
    importance: Annotated[int, Body(ge=0)],  # gt --> greater or equal than
    q: Union[str, None] = None,
):
    """Expected body like:
    {
        "product": {
            "name": "Foo",
            "description": "The pretender",
            "price": 42.0,
            "tax": 3.2
        },
        "importance": 5
    }
    """
    results = {
        "product_id": product_id,
        "product": product,
        "importance": importance
    }
    if q:
        results.update({"q": q})
    return results


#####################################################################
# Body - Nested Models
#####################################################################
@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    results = {"item_id": item_id, "item": item}
    return results


#####################################################################
# Deeply nested models
#####################################################################
@app.post("/offers/")
async def create_offer(offer: Offer):
    return offer


#####################################################################
# Bodies of pure lists
#####################################################################
@app.post("/images/multiple/")
async def create_multiple_images(images: List[Image]):
    return images


#####################################################################
# Bodies of arbitrary dict
#####################################################################
# Keep in mind that JSON only supports str as keys.
# But Pydantic has automatic data conversion.
# This means that, even though your API clients can only send strings as keys,
# as long as those strings contain pure integers, Pydantic will convert them
# and validate them.
# For this example the dict you receive as weights will actually have int keys
# and float values.
@app.post("/index-weights/")
async def create_index_weights(weights: Dict[int, float]):
    """Expected body like:
    {
        "1": 0,
        "2": 0.10,
        "3": 3.4
    }
    """
    return weights


#####################################################################
# To execute the process
#   fastapi dev main_body.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
