from fastapi import FastAPI
from typing import Dict
import uvicorn

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to the API"}

@app.get("/api/hello")
def hello() -> Dict[str, str]:
    return {"message": "Hello World"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)