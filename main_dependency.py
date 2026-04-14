"""Source:
https://fastapi.tiangolo.com/tutorial/dependencies/
"""
from typing import Union

from contextlib import asynccontextmanager
from fastapi import Cookie, FastAPI, Depends, HTTPException, Header
from typing_extensions import Annotated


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
fake_items_db = [
    {"item_name": "Foo"},
    {"item_name": "Bar"},
    {"item_name": "Baz"}
]


#####################################################################
# Dependency Injection
#####################################################################
tag = 'Dependency-Injection'


async def common_parameters(
    q: Union[str, None] = None, skip: int = 0, limit: int = 100
):
    return {"q": q, "skip": skip, "limit": limit}


@app.get("/items/", tags=[tag])
async def read_items(commons: Annotated[dict, Depends(common_parameters)]):
    """Same params are shared between items and users."""
    return commons


@app.get("/users/", tags=[tag])
async def read_users(commons: Annotated[dict, Depends(common_parameters)]):
    """Same params are shared between items and users."""
    return commons


#####################################################################
# Share Annotated dependencies
#####################################################################
tag = 'Annotated-dependency'
CommonsDep = Annotated[dict, Depends(common_parameters)]


@app.get("/items_shared/", tags=[tag])
async def read_items_shared(commons: CommonsDep):
    """Same annotation is shared between items_shared and users_shared."""
    return commons


@app.get("/users_shared/", tags=[tag])
async def read_users_shared(commons: CommonsDep):
    return commons


#####################################################################
# Classes as dependencies
#####################################################################
tag = 'Classes-dependency'


class CommonQueryParams:
    def __init__(self,
                 q: Union[str, None] = None,
                 skip: int = 0,
                 limit: int = 100):
        self.q = q
        self.skip = skip
        self.limit = limit


# async def read_items_class(commons: Annotated[CommonQueryParams, Depends(CommonQueryParams)]):  # Long format  # noqa
@app.get("/items_class/", tags=[tag])
async def read_items_class(commons: Annotated[CommonQueryParams, Depends()]):  # Short format  # noqa
    """This endpoint include a class as dependency."""
    response = {}
    if commons.q:
        response.update({"q": commons.q})
    items = fake_items_db[commons.skip: commons.skip + commons.limit]
    response.update({"items": items})
    return response


#####################################################################
# Sub-dependencies
#####################################################################
tag = 'Sub-dependencies'


def query_extractor(q: str = None):
    return q


def query_or_cookie_extractor(
    q: Annotated[str, Depends(query_extractor)],
    last_query: Annotated[str, Cookie()] = None,
):
    if not q:
        return last_query
    return q


@app.get("/items_deep/", tags=[tag])
async def read_query_deep(
    query_or_default: Annotated[str, Depends(query_or_cookie_extractor)],
):
    return {"q_or_cookie": query_or_default}


#####################################################################
# Dependencies in path operation decorators
#####################################################################
tag = 'Path-dependency'


async def verify_token(
    x_token: Annotated[str, Header()] = "fake-super-secret-token"
):
    """Other value than "fake-super-secret-token" raise an error."""
    if x_token != "fake-super-secret-token":
        raise HTTPException(status_code=400, detail="X-Token header invalid")


async def verify_key(
    x_key: Annotated[str, Header()] = "fake-super-secret-key"
):
    """Other value than "fake-super-secret-key" raise an error."""
    if x_key != "fake-super-secret-key":
        raise HTTPException(status_code=400, detail="X-Key header invalid")
    return x_key


@app.get(
    "/items_path/",
    dependencies=[Depends(verify_token), Depends(verify_key)],
    tags=[tag]
)
async def read_items_path():
    return [{"item": "Foo"}, {"item": "Bar"}]


#####################################################################
# To execute the process
#   fastapi dev main_dependency.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
