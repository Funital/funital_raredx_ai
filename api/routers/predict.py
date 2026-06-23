from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from api.db import get_db
from api.schemas.predict import PredictionRequest, PredictionResponse
from api.cruds.prediction import calculate_raredx_prioritization

router = APIRouter(prefix="/predict", tags=["Prediction"])

@router.post("", response_model=PredictionResponse)
def predict_rare_disease_and_genes(payload: PredictionRequest, db: Session = Depends(get_db)):
    try:
        diseases, genes = calculate_raredx_prioritization(db, payload.hpo_ids)
        return PredictionResponse(
            candidate_diseases_top3=diseases,
            candidate_genes_top10=genes
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")