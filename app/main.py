import time

from fastapi import FastAPI, Response, status, HTTPException
from httpx import post
from pydantic import BaseModel
from typing import Optional
from random import randrange

import psycopg
from psycopg.rows import dict_row

from fastapi.params import Depends
from sqlalchemy.orm import Session

from .database import engine, get_db
from . import models, schemas
from .utils import pwd_context

from .routers import post, user, auth, vote

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)


while True:
    try:
        conn = psycopg.connect(
            host="localhost",
            dbname="fastapi",
            user="postgres",
            password="YourNewPassword123",
            row_factory=dict_row
        )
        cursor = conn.cursor()
        print("Database connection was successful")
        break
    except Exception as error:
        print("connecting to the database failed")
        print("Error:", error)
        time.sleep(2)

my_posts=[{"title": "title of post 1", "content": "content of post 1", "id": 1},
          {"title": "favorite foods", "content": "I like pizza", "id": 2}]

def find_post(id):
    for p in my_posts:
        if p['id'] == id:
            return p

def find_index_post(id):
    for i, p in enumerate(my_posts):
        if p['id'] == id:
            return i
        
@app.get("/")
def root():
    return {"message": "Welcome to my API"}

