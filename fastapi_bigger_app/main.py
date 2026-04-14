"""Source:
https://fastapi.tiangolo.com/tutorial/bigger-applications/
"""
from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI

from .dependencies import get_query_token, get_token_header
from .internal import admin
from .routers import items, users


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Actions to do before starting
    print('Starting....')
    yield
    # Actions to do after starting
    print('End')


app = FastAPI(dependencies=[Depends(get_query_token)],
              lifespan=lifespan)


app.include_router(users.router)
app.include_router(items.router)
app.include_router(
    admin.router,
    prefix="/admin",
    tags=["admin"],
    dependencies=[Depends(get_token_header)],
    responses={418: {"description": "I'm a teapot"}},
)


@app.get("/")
async def root():
    return {"message": "Hello Bigger Applications!"}


#####################################################################
# To execute the process
#   uvicorn fastapi_bigger_app.main:app --reload
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
