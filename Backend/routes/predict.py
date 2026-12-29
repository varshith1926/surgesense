from fastapi import APIRouter, HTTPException
from services.provider_api import ProviderError
from schemas.ride_input import RideInput
from services.predictor import predict_surge
from services.enrichment import enrich_input

router = APIRouter()

@router.post("/predict")
def predict(data: RideInput):
    try:
        enriched_data = enrich_input(data)
    except ProviderError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from None

    surge = predict_surge(enriched_data)

    return {
        "surge_multiplier": round(surge, 2),
        "processed_data": enriched_data
    }