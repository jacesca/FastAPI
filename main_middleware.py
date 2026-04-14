"""Source:
https://fastapi.tiangolo.com/tutorial/middleware/
"""
import time

from contextlib import asynccontextmanager
from fastapi import FastAPI, Request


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
# Security
#####################################################################

#####################################################################
# Middleware
#####################################################################
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response


#####################################################################
# Endpoints
#####################################################################
@app.get("/items/")
async def read_items_free():
    return {"items": ['foo', 'bar', 'baz']}


#####################################################################
# To execute the process
#   fastapi dev main_middleware.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
