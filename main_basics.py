"""Source:
https://fastapi.tiangolo.com/tutorial/first-steps/
https://fastapi.tiangolo.com/tutorial/path-params/
https://fastapi.tiangolo.com/tutorial/query-params/
https://fastapi.tiangolo.com/tutorial/body/
https://fastapi.tiangolo.com/tutorial/query-params-str-validations/
"""
from contextlib import asynccontextmanager
from typing import Union, List
from fastapi import FastAPI, Query
from typing_extensions import Annotated
from pydantic import BaseModel
from enum import Enum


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
    price: float
    is_offer: Union[bool, None] = None


class Product(BaseModel):
    name: str
    description: Union[str, None] = None
    price: float
    tax: Union[float, None] = None


class User(BaseModel):
    username: str
    full_name: Union[str, None] = None


class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"


fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"},
                 {"item_name": "Baz"}]


#####################################################################
# Basics
#####################################################################
# http://127.0.0.1:8000/
@app.get("/")
async def read_root() -> dict:
    """Home page."""
    return {"Hello": "World"}


#####################################################################
# Order matters
#####################################################################
# The path for /users/{user_id} would match also for /users/me,
# "thinking" that it's receiving a parameter user_id with a value of "me".
# http://127.0.0.1:8000/users/me
@app.get("/users/me")
async def read_user_me():
    """Return 'the current user' as the user_id."""
    return {"user_id": "the current user"}


# http://127.0.0.1:8000/users/2
@app.get("/users/{user_id}")
async def read_user(user_id: str):
    """Return the provided user id."""
    return {"user_id": user_id}


# The first one will always be used since the path matches first.
# http://127.0.0.1:8000/users
@app.get("/users")
async def read_users():
    """List Rick and Morty."""
    return ["Rick", "Morty"]


@app.get("/users")
async def read_users2():
    """Never reach it!"""
    return ["Bean", "Elfo"]


#####################################################################
# Predefined values
#####################################################################
# http://127.0.0.1:8000/models/lenet
@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    """Return the predifined model name."""
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "Deep Learning FTW!"}
    if model_name.value == "lenet":
        return {"model_name": model_name, "message": "LeCNN all the images"}
    return {"model_name": model_name, "message": "Have some residuals"}


#####################################################################
# Query Parameters
#####################################################################
# http://127.0.0.1:8000/items/?skip=0&limit=10
@app.get("/fake_items/")
async def read_fake_item(skip: int = 0, limit: int = 10):
    """Return the items betweek skip and limit."""
    return fake_items_db[skip:skip + limit]


#####################################################################
# Optional parameters and Query parameter type conversion
#####################################################################
# When you declare a default value for non-path parameters (for now, we have
# only seen query parameters), then it is not required.
# If you don't want to add a specific value but just make it optional,
# set the default as None.
# But when you want to make a query parameter required, you can just not
# declare any default value
# http://127.0.0.1:8000/items/12
# http://127.0.0.1:8000/items/12?short=1
# http://127.0.0.1:8000/items/12?short=True
# http://127.0.0.1:8000/items/12?short=true
# http://127.0.0.1:8000/items/12?short=on
# http://127.0.0.1:8000/items/12?short=yes
@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None,
              short: bool = False) -> dict:
    """Return item details."""
    item = {"item_id": item_id}
    if q:
        item.update({"q": q})
    if not short:
        item.update({
            "description":
            "This is an amazing item that has a long description"
        })
    return item


@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    """Even put method, it only returns item details."""
    return {"item_name": item.name, "item_id": item_id}


#####################################################################
# Multiple path and query parameters
#####################################################################
# http://127.0.0.1:8000/users/1/items/12?short=true
# http://127.0.0.1:8000/users/1/items/12
@app.get("/users/{user_id}/items/{item_id}")
async def read_user_item(user_id: int,
                         item_id: str,
                         q: Union[str, None] = None,
                         short: bool = False):
    """Multiple path and query example"""
    item = {"item_id": item_id, "owner_id": user_id}
    if q:
        item.update({"q": q})
    if not short:
        item.update({
            "description":
            "This is an amazing item that has a long description"
        })
    return item


#####################################################################
# Request Body
#####################################################################
# # First version
# @app.post("/products/")
# async def create_product(product: Product):
#     """Automatically require all Product fields.
#     First version"""
#     return product
@app.post("/products/")
async def create_product(product: Product):
    """Add more information to the Model fields"""
    product_dict = product.model_dumpdict()
    if product.tax:
        price_with_tax = product.price + product.tax
        product_dict.update({"price_with_tax": price_with_tax})
    return product_dict


# Example: URL: http://127.0.0.1:8000/products/12?q=more
# Body:
# {
#     "name": "Example product",
#     "description": "This is an example of a product description.",
#     "price": 99.99,
#     "tax": 0.13
# }
# The function parameters will be recognized as follows:
# - If the parameter is also declared in the path, it will be used as a path
#   parameter.
# - If the parameter is of a singular type (like int, float, str, bool, etc)
#   parameter, it will be interpreted as a query parameter.
# - If the parameter is declared to be of the type of a Pydantic model, it will
#   parameter, it will be interpreted as a request body.
@app.put("/products/{product_id}")
async def update_product(product_id: int, product: Product,
                         q: Union[str, None] = None):
    """Fake update endpoint"""
    result = {"product_id": product_id, **product.model_dump()}
    if q:
        result.update({"q": q})
    return result


#####################################################################
# Query Parameters and String Validations
#####################################################################
# Alternative way to explicitly declare that a value is required. You can set
# the default to the literal value ...:
@app.get("/items_annotated/")
async def read_items_annotated(
    required_q: Annotated[str, Query(min_length=3)] = ...,
    q: Annotated[Union[str, None],
                 Query(min_length=3, max_length=10,
                       pattern=r"^a[\w]+z$")] = None):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    results.update({"required_q": required_q})
    if q:
        results.update({"q": q})
    return results


#####################################################################
# Query parameter list
#####################################################################
# http://localhost:8000/items_list/?q=foo&q=bar
# To declare a query parameter with a type of list, like in the example above,
# you need to explicitly use Query, otherwise it would be interpreted as a
# request body.
@app.get("/items_list/")
async def read_items_list(q: Annotated[List[str], Query()] = None):
    query_items = {"q": q}
    return query_items


#####################################################################
# Query parameter list / multiple values with defaults
#####################################################################
@app.get("/items_default_list/")
async def read_default_items_list(q: Annotated[List[str],
                                               Query()] = ["foo", "bar"]):
    query_items = {"q": q}
    return query_items


#####################################################################
# Declare metadata and alias
#####################################################################
@app.get("/items_metadata/")
async def read_items_metadata(q: Annotated[Union[str, None],
                                           Query(
                                               alias="item-query",
                                               title="Query string",
                                               description="Query string for "
                                                           "the items to "
                                                           "search",
                                               min_length=3)] = None):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results


#####################################################################
# Deprecating parameters
#####################################################################
# When you need to inform a parameter is deprecated (it will be removed soon)
@app.get("/items_deprecated/")
async def read_items_deprecated(q: Annotated[Union[str, None],
                                             Query(
                                                 alias="item-query",
                                                 title="Query string",
                                                 description="Query string "
                                                             "for the items "
                                                             "to search",
                                                 min_length=3,
                                                 max_length=50,
                                                 deprecated=True)] = None):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results


#####################################################################
# Exclude from OpenAPI
#####################################################################
# To exclude a query parameter from the generated OpenAPI schema
@app.get("/items_hidden/")
async def read_items_hidden(
    hidden_query: Annotated[Union[str, None],
                            Query(include_in_schema=False)] = None,
):
    if hidden_query:
        return {"hidden_query": hidden_query}
    else:
        return {"hidden_query": "Not found"}


#####################################################################
# To execute the process
#   fastapi dev main_basics.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
