
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import date

from database import get_db
from models import Meal

router = APIRouter(
    prefix="/api/family/meals",
    tags=["Meal Information"]
)


@router.get("/")
def get_meals(
    meal_date: date,
    db: Session = Depends(get_db)
):

    meals = db.query(Meal).filter(
        Meal.mealDate == meal_date
    ).all()

    return [
        {
            "id": meal.id,
            "mealType": meal.mealType,
            "mealName": meal.mealName,
            "description": meal.description
        }
        for meal in meals
    ]

from pydantic import BaseModel


class MealSelection(BaseModel):
    resident_id: int
    meal_id: int
    choiceDate: date


@router.post("/choose")
def choose_meal(
    data: MealSelection,
    db: Session = Depends(get_db)
):

    resident = db.query(Admission).filter(
        Admission.id == data.resident_id
    ).first()

    if not resident:
        raise HTTPException(
            status_code=404,
            detail="Resident not found"
        )

    meal = db.query(Meal).filter(
        Meal.id == data.meal_id
    ).first()

    if not meal:
        raise HTTPException(
            status_code=404,
            detail="Meal not found"
        )

    choice = MealChoice(
        resident_id=data.resident_id,
        meal_id=data.meal_id,
        choiceDate=data.choiceDate
    )

    db.add(choice)
    db.commit()
    db.refresh(choice)

    return {
        "message": "Meal selected successfully",
        "meal_id": choice.meal_id
    }
