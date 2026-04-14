"""Source:
https://fastapi.tiangolo.com/tutorial/dependencies/
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException, Header
from typing_extensions import Annotated


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Actions to do before starting
    print('Starting....')
    yield
    # Actions to do after starting
    print('End')


async def verify_token(x_token: Annotated[str, Header()]):
    if x_token != "fake-super-secret-token":
        raise HTTPException(status_code=400, detail="X-Token header invalid")


async def verify_key(x_key: Annotated[str, Header()]):
    if x_key != "fake-super-secret-key":
        raise HTTPException(status_code=400, detail="X-Key header invalid")
    return x_key


app = FastAPI(lifespan=lifespan,
              dependencies=[Depends(verify_token), Depends(verify_key)])


#####################################################################
# Data
#####################################################################

#####################################################################
# Global Dependencies
#####################################################################
tag = 'Global-dependency'


@app.get("/items/", tags=[tag])
async def read_items():
    return [{"item": "Portal Gun"}, {"item": "Plumbus"}]


@app.get("/users/", tags=[tag])
async def read_users():
    return [{"username": "Rick"}, {"username": "Morty"}]


#####################################################################
# To execute the process
#   fastapi dev main_dependency_global.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
