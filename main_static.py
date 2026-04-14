"""
Source: https://fastapi.tiangolo.com/tutorial/static-files/
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Actions to do before starting
    print('Starting....')
    yield
    # Actions to do after starting
    print('End')


app = FastAPI(lifespan=lifespan)
app.mount("/static", StaticFiles(directory="static"), name="static")

#####################################################################
# Data
#####################################################################

#####################################################################
# Endpoints
#####################################################################

#####################################################################
# To execute the process
#   fastapi dev main_static.py
# You can go directly to http://127.0.0.1:8000/static/logo.png
# To review the endpoints
#   http://127.0.0.1:8000/documentation (instead of http://127.0.0.1:8000/docs)
#   No http://127.0.0.1:8000/redoc available
#####################################################################
