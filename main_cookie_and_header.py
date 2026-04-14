"""Source:
https://fastapi.tiangolo.com/tutorial/header-params/
https://fastapi.tiangolo.com/tutorial/cookie-params/
"""
from contextlib import asynccontextmanager
from typing import Union, List

from fastapi import Cookie, FastAPI, Header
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
# Cookie Parameters
#####################################################################
# This is not working.
@app.get("/items_cookies/")
async def read_items_cookies(ads_id: Annotated[Union[str, None],
                                               Cookie()] = None):
    return {"ads_id": ads_id}


#####################################################################
# Header Parameters
#####################################################################
@app.get("/items_header/")
async def read_items_header(
    user_agent: Annotated[
        Union[str, None],
        Header(convert_underscores=False)
    ] = None
):
    return {"User-Agent": user_agent}


#####################################################################
# Duplicate headers
#####################################################################
# This example only works in postman
@app.get("/items_duplicated_headers/")
async def read_items_dup(
    x_token: Annotated[List[str],
                       Header(convert_underscores=False)] = None
):
    return {"X-Token values": x_token}


#####################################################################
# To execute the process
#   fastapi dev main_cookie_and_header.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
