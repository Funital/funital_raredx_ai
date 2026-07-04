from sqlalchemy.orm import Session
from api.models.disease import DisorderMaster
from api.models.mapping import OrphanetClinicalSignsHpo, OrphanetGeneMapping
from api.models.gene import GeneMaster
from api.schemas.predict import DiseasePredictionResult, GenePrioritizationResult
from typing import List


def calculate_raredx_prioritization(db: Session, hpo_ids: List[str]):
    if not hpo_ids:
        return [], []

    # 1. 입력받은 HPO ID들과 연관된 모든 질환 매핑 데이터를 DB에서 쿼리
    mappings = (
        db.query(OrphanetClinicalSignsHpo)
        .filter(OrphanetClinicalSignsHpo.hpo_id.in_(hpo_ids))
        .all()
    )

    disease_scores: dict = {}
    for m in mappings:
        if m.orpha_code not in disease_scores:
            disease_scores[m.orpha_code] = {"count": 0}
        disease_scores[m.orpha_code]["count"] += 1

    # 2. 질환 마스터 정보 결합 및 정렬하여 Top-3 도출
    predicted_diseases = []
    sorted_diseases = sorted(
        disease_scores.items(), key=lambda x: x[1]["count"], reverse=True
    )[:3]

    top_orpha_codes = [orpha_code for orpha_code, _ in sorted_diseases]

    for orpha_code, stat in sorted_diseases:
        disease_info = (
            db.query(DisorderMaster)
            .filter(DisorderMaster.orpha_code == orpha_code)
            .first()
        )
        if disease_info:
            prob = min(99.9, round((stat["count"] / len(hpo_ids)) * 100, 1))
            predicted_diseases.append(
                DiseasePredictionResult(
                    disease_id=disease_info.orpha_code,
                    disease_name=disease_info.disease_name,
                    probability=prob,
                    matching_hpo_count=stat["count"],
                )
            )

    # 3. 도출된 Top Diseases와 매핑된 원인 유전자 리스트 추출 및 Top-10 우선순위화
    predicted_genes = []
    if top_orpha_codes:
        gene_mappings = (
            db.query(OrphanetGeneMapping)
            .filter(OrphanetGeneMapping.orpha_code.in_(top_orpha_codes))
            .order_by(OrphanetGeneMapping.association_type_id)
            .limit(10)
            .all()
        )

        for gm in gene_mappings:
            gene_info = (
                db.query(GeneMaster)
                .filter(GeneMaster.gene_id == gm.gene_id)
                .first()
            )
            if gene_info:
                evidence_level = "Assessed" if gm.association_status == "Assessed" else "Not assessed"
                predicted_genes.append(
                    GenePrioritizationResult(
                        gene_symbol=gene_info.gene_symbol,
                        gene_name=gene_info.gene_name,
                        prioritization_score=1.0,
                        evidence_level=evidence_level,
                    )
                )

    return predicted_diseases, predicted_genes
