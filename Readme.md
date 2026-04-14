# End to End project
An introduction to FastAPI

- main_basics.py: for FastAPI first approach and query parameters.
- main_body.py: for FastAPI body parameters.

## Instruction
1. To run it:
```
fastapi dev main_basics.py
```
or
```
uvicorn main_basics:app –-reload
```
> where main_basics is the name of the file and app is the name of the FastAPI variable.

Endpoints details: 
- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/redoc

The openapi.json can be checked at: **http://127.0.0.1:8000/openapi.json**

2. To avoid the error **ImportError: cannot import name 'Doc' from 'typing_extensions'**, you need to reinstall `typing_extensions`
```
pip install typing_extensions>=4.8 --upgrade
```

## Installing using GitHub
- Fork the project into your GitHub
- Clone it into your dektop
```
git clone https://github.com/jacesca/End-to-End-ML.git
```
- Setup environment (it requires python3)
```
python -m venv venv
source venv/bin/activate  # for Unix-based system
venv\Scripts\activate  # for Windows
```
- Install requirements
```
pip install -r requirements.txt
```

## Required libraries
```
pip install fastapi
pip install uvicorn
pip install typing_extensions>=4.8 --upgrade
pip install python-multipart
pip install pyjwt
pip install "passlib[bcrypt]"
pip install dotenv
pip install sqlalchemy
pip install pytest
```


## More documentation
- https://stackoverflow.com/questions/71528875/signal-handling-in-uvicorn-with-fastapi
- https://stackoverflow.com/questions/76322463/how-to-initialise-a-global-object-or-variable-and-reuse-it-in-every-fastapi-endp/76322910#76322910