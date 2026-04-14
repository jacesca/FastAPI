## Others
- Proyect in GitHub: https://github.com/jacesca/End-to-End-ML
- Commands to save the environment requirements:
```
conda list -e > requirements.txt
# or
pip list --format=freeze > requirements.txt

conda env export > flask_env.yml
```
- For coding style
```
black model.py
flake8 model.py
```
- For generating a secure random secret key
```
openssl rand -hex 32
```

## Extra documentation
- [Tutorial - User Guide](https://fastapi.tiangolo.com/tutorial/)
- [Available data types](https://docs.pydantic.dev/latest/concepts/types/)
- [FastAPI Tutorial: An Introduction to Using FastAPI](https://www.datacamp.com/tutorial/introduction-fastapi-tutorial)
- [Concurrency and async / await](https://fastapi.tiangolo.com/async/#in-a-hurry)
- [CTRL^C doesn't work while startup in progress](https://github.com/encode/uvicorn/issues/1301)
- [Lifespan Events](https://fastapi.tiangolo.com/advanced/events/#alternative-events-deprecated)
