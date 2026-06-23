from sqlalchemy.orm import Session
from api.models.disease import DiseaseMaster
from api.models.mapping import DiseaseHpoMapping
from api.models.gene import DiseaseGeneMapping, GeneMaster
from api.schemas.predict import DiseasePredictionResult, GenePrioritizationResult
from typing import List
import random

def calculate_raredx_prioritization(db: Session, hpo_ids: List[str]):
    """
    ERD 가이드라인 구조에 맞게 매핑 테이블을 조회하여 
    Top-3 질환과 Top-10 유전자를 연산(우선순위화)하는 핵심 비즈니스 로직 함수
    """
    if not hpo_ids:
        return [], []

    # 1. 입력받은 HPO ID들과 연관된 모든 질환 매핑 데이터를 DB에서 쿼리
    mappings = db.query(DiseaseHpoMapping).filter(DiseaseHpoMapping.hpo_id.in_(hpo_ids)).all()
    
    disease_scores = {}
    for m in mappings:
        # 가상의 가중치 스코어링 로직 (Intersection over HPO 입력을 기반으로 가중 계산)
        if m.disease_id not in disease_scores:
            disease_scores[m.disease_id] = {"count": 0, "confidence_sum": 0.0}
        disease_scores[m.disease_id]["count"] += 1
        disease_scores[m.disease_id]["confidence_sum"] += float(m.confidence_score or 1.0)

    # 2. 질환 마스터 정보 결합 및 정렬하여 Top-3 도출
    predicted_diseases = []
    sorted_diseases = sorted(disease_scores.items(), key=lambda x: (x[1]["count"], x[1]["confidence_sum"]), reverse=True)[:3]
    
    top_disease_ids = [d_id for d_id, _ in sorted_diseases]

    for d_id, stat in sorted_diseases:
        disease_info = db.query(DiseaseMaster).filter(DiseaseMaster.disease_id == d_id).first()
        if disease_info:
            # 프로토타입용 확률 정규화 모방 스코어 계산
            prob = min(99.9, round((stat["count"] / len(hpo_ids)) * 100, 1))
            predicted_diseases.append(
                DiseasePredictionResult(
                    disease_id=disease_info.disease_id,
                    disease_name=disease_info.disease_name,
                    probability=prob,
                    matching_hpo_count=stat["count"]
                )
            )

    # 3. 도출된 Top Diseases와 매핑된 원인 유전자(Gene Master) 리스트 추출 및 Top-10 우선순위화
    predicted_genes = []
    if top_disease_ids:
        gene_mappings = db.query(DiseaseGeneMapping)\
            .filter(DiseaseGeneMapping.disease_id.in_(top_disease_ids))\
            .order_with(DiseaseGeneMapping.confidence_score.desc())\
            .limit(10).all()

        for gm in gene_mappings:
            gene_info = db.query(GeneMaster).filter(GeneMaster.gene_id == gm.gene_id).first()
            if gene_info:
                # Evidence 매핑 기반 레벨 분류 프로토타입화
                evidence_lvl = "Strong" if float(gm.confidence_score or 0) > 4.0 else "Moderate"
                predicted_genes.append(
                    GenePrioritizationResult(
                        gene_symbol=gene_info.gene_symbol,
                        gene_name=gene_info.gene_name,
                        prioritization_score=float(gm.confidence_score or 0.5),
                        evidence_level=evidence_lvl
                    )
                )

    return predicted_diseases, predicted_genes