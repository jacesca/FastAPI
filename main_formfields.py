"""Source: https://fastapi.tiangolo.com/tutorial/request-forms/
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI, Form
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

#####################################################################
# Form Data
#####################################################################
@app.post("/login/")
async def login(username: Annotated[str, Form()],
                password: Annotated[str, Form()]):
    return {"username": username}


#####################################################################
# To execute the process
#   fastapi dev main_formfields.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
