"""
Source: https://fastapi.tiangolo.com/tutorial/background-tasks/
"""
from contextlib import asynccontextmanager
from typing import Union
from typing_extensions import Annotated
from fastapi import BackgroundTasks, Depends, FastAPI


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
# Util functions
#####################################################################
# First method
def write_notification(email: str, message=""):
    with open("files/log1.txt", mode="a") as email_file:
        content = f"notification for {email}: {message}"
        email_file.write(content)


# Second method
def write_log(message: str):
    with open("files/log2.txt", mode="a") as log:
        log.write(message)


def get_query(background_tasks: BackgroundTasks, q: Union[str, None] = None):
    if q:
        message = f"found query: {q}\n"
        background_tasks.add_task(write_log, message)
    return q


#####################################################################
# Endpoints
#####################################################################
@app.post("/send-notification1/{email}")
async def send_notification1(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(
        write_notification,
        email,
        message="some notification"
    )
    return {"message": "Notification sent in the background"}


# In this example, the messages will be written to the log.txt file
# after the response is sent. # If there was a query in the request,
# it will be written to the log in a background task.
# And then another background task generated at the path operation function
# will write a message using the email path parameter.
@app.post("/send-notification2/{email}")
async def send_notification2(
    email: str,
    background_tasks: BackgroundTasks,
    q: Annotated[str, Depends(get_query)]
):
    message = f"message to {email}\n"
    background_tasks.add_task(write_log, message)
    return {"message": "Message sent"}


#####################################################################
# To execute the process
#   fastapi dev main_backtasks.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
