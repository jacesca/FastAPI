"""
Source: https://fastapi.tiangolo.com/tutorial/debugging/
"""
import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI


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
def root():
    a = "a"
    b = "b" + a
    return {"hello world": b}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

#####################################################################
# To execute the process
#   python main_debug.py
#   fastapi dev main_debug.py
# You can run this file from your vscode instance directly.
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
# To run the tests
#   pytest
# or
#   pytest main_test.py
#####################################################################
