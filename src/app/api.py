from fastapi import APIRouter, Query
from .model import ModelService

router = APIRouter()
service = ModelService()

@router.get('/predict')
async def predict(country: str = Query(None, description='Country code or name')):
    preds = service.predict(country=country)
    return {"country": country, "prediction": preds}


@router.get('/predict/all')
async def predict_all():
    preds = service.predict_all()
    return {"prediction": preds}
