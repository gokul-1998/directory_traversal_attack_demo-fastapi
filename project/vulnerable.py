from fastapi import FastAPI, Request
from fastapi.responses import FileResponse
import os

app = FastAPI()

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), 'files'))

@app.get("/read-file")
def read_file(file_name: str):
    file_path = os.path.join(BASE_DIR, file_name)
    
    if not os.path.exists(file_path):
        return {"error": "File not found"}
    print(file_path)
    return FileResponse(file_path)
