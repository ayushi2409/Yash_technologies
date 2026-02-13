from pydantic import BaseModel

class MealCreate(BaseModel):
    food_name: str
    calories: int
    protein: float
    carbs: float
    fats: float
