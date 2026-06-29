from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class BookSchema(BaseModel):
    id: int
    title: str
    author: str
    category: str
    year: int

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019
    }
]

@app.get("/health")
def check_health():
    return {"message": "Library API is running"}

@app.get("/books", response_model=List[BookSchema])
def get_all_books():
    return books
