"""
Source: https://fastapi.tiangolo.com/tutorial/metadata/
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI

description = """
DemoApp API helps you do awesome stuff. 🚀

## Items

You can **read items**.

## Users

You will be able to:

* **Create users** (_not implemented_).
* **Read users**.
"""

tags_metadata = [
    {
        "name": "users",
        "description": "Operations with users. The **login** logic is also here.",  # noqa
    },
    {
        "name": "items",
        "description": "Manage items. So _fancy_ they have their own docs.",
        "externalDocs": {
            "description": "Items external docs",
            "url": "https://fastapi.tiangolo.com/",
        },
    },
]


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Actions to do before starting
    print('Starting....')
    yield
    # Actions to do after starting
    print('End')


app = FastAPI(
    lifespan=lifespan,
    title='DemoApp',
    description=description,
    summary="Jacesca's favority app. Everybody confirm!",
    version="1.0",
    terms_of_service="http://example.com/terms/",
    contact={
        "name": "Jacesca",
        "url": "https://www.linkedin.com/in/jacesca/",
        "email": "jacesca@gmail.com"
    },
    license_info={
        "name": "Apache 2.0",
        # "url": "https://www.apache.org/licenses/LICENSE-2.0.html",
        "identifier": "MIT",
    },
    openapi_tags=tags_metadata,
    # If you want to disable the OpenAPI schema completely you can set
    # openapi_url=None, that will also disable the documentation user
    # interfaces that use it.
    openapi_url="/api/v1/openapi.json",
    # openapi_url=None
    docs_url="/documentation",
    redoc_url=None,
)


#####################################################################
# Data
#####################################################################

#####################################################################
# Endpoints
#####################################################################
@app.get("/items/", tags=["items"])
async def get_items():
    return [{"name": "wand"}, {"name": "flying broom"}]


@app.get("/users/", tags=["users"])
async def get_users():
    return [{"name": "Harry"}, {"name": "Ron"}]


#####################################################################
# To execute the process
#   fastapi dev main_metadata.py
# To review the endpoints
#   http://127.0.0.1:8000/documentation (instead of http://127.0.0.1:8000/docs)
#   No http://127.0.0.1:8000/redoc available
#####################################################################
