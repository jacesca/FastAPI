"""
Source: https://fastapi.tiangolo.com/tutorial/testing/
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.testclient import TestClient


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
# Endpoints
#####################################################################
@app.get("/")
async def read_main():
    return {"msg": "Hello World"}


#####################################################################
# Tests
#####################################################################
client = TestClient(app)


# Notice that the testing functions are normal def, not async def.
def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"msg": "Hello World"}

#####################################################################
# To execute the process
#   fastapi dev main_test.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
# To run the tests
#   pytest
# or
#   pytest main_test.py
#####################################################################
