"""Source:
https://fastapi.tiangolo.com/tutorial/handling-errors/
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Path, Request
from fastapi.responses import JSONResponse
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
items = {"foo": "The Foo Wrestlers"}


#####################################################################
# Custom exception handlers
#####################################################################
class UnicornException(Exception):
    def __init__(self, name: str):
        self.name = name


@app.exception_handler(UnicornException)
async def unicorn_exception_handler(request: Request, exc: UnicornException):
    return JSONResponse(
        status_code=418,
        content={"message": f"Oops! {exc.name} did something. There goes a rainbow..."},  # noqa
    )


#####################################################################
# Use HTTPException
#####################################################################
@app.get("/items/{item_id}")
async def read_item(
    item_id: Annotated[str, Path(description='Only ID "foo" exists, any other raises an error!')]  # noqa
):
    if item_id not in items:
        raise HTTPException(
            status_code=404,
            detail="Item not found!",
            headers={"X-Error": "There goes my error"},
        )
    return {"item": items[item_id]}


#####################################################################
# Custom exception handlers
#####################################################################
# any name but with "yolo" fail
@app.get("/unicorns/{name}")
async def read_unicorn(
    name: Annotated[str, Path(description='With name "yolo", it raises an error!')]  # noqa
):
    if name == "yolo":
        raise UnicornException(name=name)
    return {"unicorn_name": name}


#####################################################################
# To execute the process
#   fastapi dev main_handling_errors.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
