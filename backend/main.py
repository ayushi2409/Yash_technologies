
from fastapi import FastAPI
# from database import init_db
# from schemas import MealCreate
# import crud
# from contextlib import asynccontextmanager

# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     init_db()
#     yield

# app = FastAPI(lifespan=lifespan)

# @app.post("/log")
# def log_meal(meal: MealCreate):
#     crud.insert_meal(meal)
#     return {"message": "Logged successfully"}

# @app.get("/summary")
# def read_summary():
#     return crud.get_summary()

app=FastAPI()
@app.get("/")
def get_user():
    return {"message": "hello"}

