from pydantic import BaseModel
from typing import List, Optional

# 예측 요청 데이터 스키마
class PredictionRequest(BaseModel):
    hpo_ids: List[str] # 유저가 선택하거나 추출된 HPO ID 목록 (예: ["HP:0001324", "HP:0002188"])

# 예측 결과 스키마
class DiseasePredictionResult(BaseModel):
    disease_id: str
    disease_name: str
    probability: float
    matching_hpo_count: int

class GenePrioritizationResult(BaseModel):
    gene_symbol: str
    gene_name: Optional[str]
    prioritization_score: float
    evidence_level: str

class PredictionResponse(BaseModel):
    candidate_diseases_top3: List[DiseasePredictionResult]
    candidate_genes_top10: List[GenePrioritizationResult]