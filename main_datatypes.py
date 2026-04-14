"""Source: https://fastapi.tiangolo.com/tutorial/extra-data-types/
Common data types, like:
int
float
str
bool
UUID
datetime.datetime
datetime.date
datetime.time
datetime.timedelta
frozenset
bytes
Decimal
More datatypes: https://docs.pydantic.dev/latest/concepts/types/
"""
from contextlib import asynccontextmanager
from datetime import datetime, time, timedelta
from typing import Union
from uuid import UUID

from fastapi import Body, FastAPI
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
# Extra Data Types
#####################################################################
# UID example: e82e1085-8e76-4b93-9ed4-22344ad3782d
@app.put("/items/{item_id}")
async def read_items(
    item_id: UUID,
    start_datetime: Annotated[datetime, Body()],
    end_datetime: Annotated[datetime, Body()],
    process_after: Annotated[timedelta, Body()],
    repeat_at: Annotated[Union[time, None], Body()] = None,
):
    start_process = start_datetime + process_after
    duration = end_datetime - start_process
    return {
        "item_id": item_id,
        "start_datetime": start_datetime,
        "end_datetime": end_datetime,
        "process_after": process_after,
        "repeat_at": repeat_at,
        "start_process": start_process,
        "duration": duration,
    }


#####################################################################
# To execute the process
#   fastapi dev main_datatypes.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
