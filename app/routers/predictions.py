from fastapi import APIRouter
from app.ml_model import predict

router = APIRouter()

@router.get("/predict")
def make_prediction(age: int, salary: float):
    result = predict(age, salary)
    return {"prediction": int(result)}
