"""
Source:
https://fastapi.tiangolo.com/tutorial/path-params-numeric-validations/
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI, Path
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
# Path Parameters and Numeric Validations
#####################################################################
@app.get("/items_path/{item_id}")
async def read_items_path(
    item_id: Annotated[int, Path(title="The ID of the item to get",
                                 description="This is an example of desc.",
                                 ge=1, le=9)], q: str
):
    results = {"item_id": item_id}
    if q:
        results.update({"q": q})
    return results


#####################################################################
# To execute the process
#   fastapi dev main_path.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
