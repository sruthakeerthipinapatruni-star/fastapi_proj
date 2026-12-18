from fastapi import FastAPI
from core.config import settings

app = FastAPI(
    title=settings.title,
    description=settings.description,
    version=settings.version
)

@app.get('/')
def hello_world():
    return {"message":"Hello World! I am learning fastAPI"}