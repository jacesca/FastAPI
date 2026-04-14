"""Source:
https://fastapi.tiangolo.com/tutorial/request-files/
https://fastapi.tiangolo.com/tutorial/request-forms-and-files/
More:
https://stackoverflow.com/questions/63580229/how-to-save-uploadfile-in-fastapi
"""
from typing import List

from contextlib import asynccontextmanager
from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import HTMLResponse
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
# Util functions
#####################################################################
def save_file(file_location: str, data: bytes) -> None:
    with open(file_location, "wb+") as file_object:
        file_object.write(data)


#####################################################################
# File and UploadFile from fastapi
#####################################################################
# Works well with small files
@app.post("/files/")
async def create_file(uploaded_file: Annotated[bytes, File()]):
    file_location = "uploaded-files/saved_with_file_data.txt"
    save_file(file_location, uploaded_file)
    return {"file_size": len(uploaded_file)}


# We have more options and it is more robust
@app.post("/uploadfile/")
async def create_upload_file(uploaded_file: UploadFile):
    file_location = f"uploaded-files/saved_with_uploadfile_{uploaded_file.filename}"  # noqa
    save_file(file_location, uploaded_file.file.read())
    return {"filename": uploaded_file.filename}


#####################################################################
# Optional File Upload
#####################################################################
@app.post("/files_optional/")
async def create_optional_file(uploaded_file: Annotated[bytes, File()] = None):
    if not uploaded_file:
        return {"message": "No file sent"}
    else:
        file_location = "uploaded-files/saved_with_file_data.txt"
        save_file(file_location, uploaded_file)
        return {"file_size": len(uploaded_file)}


@app.post("/uploadfile_optional/")
async def create_optional_upload_file(uploaded_file: UploadFile = None):
    if not uploaded_file:
        return {"message": "No upload file sent"}
    else:
        file_location = f"uploaded-files/saved_with_uploadfile_{uploaded_file.filename}"  # noqa
        save_file(file_location, uploaded_file.file.read())
        return {"filename": uploaded_file.filename}


#####################################################################
# UploadFile with Additional Metadata
#####################################################################
@app.post("/files_metadata/")
async def create_file_metadata(uploaded_file: Annotated[bytes, File(description="Please select the file to read as bytes")]):  # noqa
    file_location = "uploaded-files/saved_with_file_data.txt"
    save_file(file_location, uploaded_file)
    return {"file_size": len(uploaded_file)}


@app.post("/uploadfile_metadata/")
async def create_upload_file_metadata(
    uploaded_file: Annotated[UploadFile, File(description="Please select the file to read as UploadFile")],  # noqa
):
    file_location = f"uploaded-files/saved_with_uploadfile_{uploaded_file.filename}"  # noqa
    save_file(file_location, uploaded_file.file.read())
    return {"filename": uploaded_file.filename}


#####################################################################
# Multiple File Uploads
#####################################################################
@app.post("/multi_files/")
async def create_multi_files(files: Annotated[List[bytes], File()]):
    return {"file_sizes": [len(file) for file in files]}


@app.post("/multi_uploadfiles/")
async def create_multi_upload_files(files: List[UploadFile]):
    return {"filenames": [file.filename for file in files]}


# Go to http://127.0.0.1:8000/ for testing
@app.get("/")
async def main():
    content = """
    <body>
        <form action="/multi_files/" enctype="multipart/form-data"
              method="post">
            <input name="files" type="file" multiple>
            <input type="submit">
        </form>
        <form action="/multi_uploadfiles/" enctype="multipart/form-data"
              method="post">
            <input name="files" type="file" multiple>
            <input type="submit">
        </form>
    </body>
    """
    return HTMLResponse(content=content)


#####################################################################
# Request Forms and Files
#####################################################################
@app.post("/files_form/")
async def create_file_form(
    file: Annotated[bytes, File()],
    fileb: Annotated[UploadFile, File()],
    token: Annotated[str, Form()],
):
    return {
        "file_size": len(file),
        "token": token,
        "fileb_content_type": fileb.content_type,
    }


#####################################################################
# To execute the process
#   fastapi dev main_requestfiles.py
# To review the endpoints
#   http://127.0.0.1:8000/docs
#   http://127.0.0.1:8000/redoc
#####################################################################
