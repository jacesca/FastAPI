"""Source: https://fastapi.tiangolo.com/tutorial/response-status-code/
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI, status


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
# Response Status Code
#####################################################################
@app.post("/items_default_statuscode/")
async def create_item_default_status_code(name: str):
    return {"name": name}


# @app.post("/items_with_201_statuscode/", status_code=201)
@app.post("/items_with_201_statuscode/", status_code=status.HTTP_201_CREATED)
async def create_item_201_status_code(name: str):
    return {"name": name}


#####################################################################
# To execute the process
#   fastapi dev main_responsestatus.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
