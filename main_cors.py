"""
Source: https://fastapi.tiangolo.com/tutorial/cors/
CORS (Cross-Origin Resource Sharing)¶
CORS or "Cross-Origin Resource Sharing" refers to the situations when a
frontend running in a browser has JavaScript code that communicates with
a backend, and the backend is in a different "origin" than the frontend.
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Actions to do before starting
    print('Starting....')
    yield
    # Actions to do after starting
    print('End')


app = FastAPI(lifespan=lifespan)

origins = [
    "http://localhost.tiangolo.com",
    "https://localhost.tiangolo.com",
    "http://localhost",
    "http://localhost:8080",
    "http://localhost:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


#####################################################################
# Data
#####################################################################

#####################################################################
# Security
#####################################################################

#####################################################################
# Middleware
#####################################################################
@app.get("/")
async def main():
    return {"message": "Hello World"}


#####################################################################
# Endpoints
#####################################################################
@app.get("/items/")
async def read_items_free():
    return {"items": ['foo', 'bar', 'baz']}


#####################################################################
# To execute the process
#   fastapi dev main_cors.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
