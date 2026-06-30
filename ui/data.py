import pandas as pd

SAMPLE_CLINICAL_NOTE = """Patient is a 5-year-old male presenting with severe muscle weakness, delayed motor development, and mild intellectual disability. Physical examination noted calf muscle pseudohypertrophy. Serum creatine kinase (CK) levels are significantly elevated."""

MOCK_HPO_TERMS = [
    {"HPO ID": "HP:0001324", "Phenotype": "Muscle weakness (근육 약화)", "Score": 0.95},
    {"HPO ID": "HP:0002188", "Phenotype": "Delayed motor development (운동 발달 지연)", "Score": 0.89},
    {"HPO ID": "HP:0001249", "Phenotype": "Intellectual disability (지적 장애)", "Score": 0.72},
    {"HPO ID": "HP:0003707", "Phenotype": "Calf muscle pseudohypertrophy (종아리 근육 가성비대)", "Score": 0.98},
]

MOCK_DISEASES = pd.DataFrame({
    "Disease Name (ORPHA Code)": [
        "Duchenne muscular dystrophy (ORPHA:98895)",
        "Becker muscular dystrophy (ORPHA:98896)",
        "Limb-girdle muscular dystrophy (ORPHA:204)"
    ],
    "Probability (%)": [88.5, 62.1, 35.4],
    "Matching HPO Count": [4, 3, 2]
})

MOCK_GENES = pd.DataFrame({
    "Gene Symbol": ["DMD", "EMD", "LMNA", "CAPN3", "SGCG", "SGCA", "SGCB", "SGCD", "TCAP", "TRIM32"],
    "Prioritization Score": [0.99, 0.76, 0.68, 0.55, 0.49, 0.42, 0.38, 0.35, 0.28, 0.21],
    "Evidence Level": ["Strong", "Moderate", "Moderate", "Limited", "Limited", "Limited", "Limited", "Limited", "Limited", "Limited"]
})

PATIENT_DISEASES = [
    {
        "name": "뒤셴 근이영양증 (Duchenne Muscular Dystrophy)",
        "orpha": "ORPHA:98895",
        "probability": 88.5,
        "summary": "근육이 점차 약해지는 유전성 희귀질환입니다. 주로 남아에서 발생하며, 근육 효소(CK) 수치 상승, 걷기 지연, 종아리 근육 비대 등이 특징입니다.",
        "symptoms": ["근육 약화", "걷기 발달 지연", "종아리 근육이 비정상적으로 커 보임", "잦은 넘어짐"],
        "gene": "DMD 유전자 이상",
    },
    {
        "name": "베커 근이영양증 (Becker Muscular Dystrophy)",
        "orpha": "ORPHA:98896",
        "probability": 62.1,
        "summary": "뒤셴 근이영양증과 유사하지만 증상이 더 늦게, 더 천천히 나타나는 희귀질환입니다. 같은 DMD 유전자 돌연변이가 원인입니다.",
        "symptoms": ["근육 약화 (경미~중등도)", "운동 능력 저하", "심장 이상 가능성"],
        "gene": "DMD 유전자 이상",
    },
    {
        "name": "사지 근위부 근이영양증 (Limb-Girdle Muscular Dystrophy)",
        "orpha": "ORPHA:204",
        "probability": 35.4,
        "summary": "어깨와 골반 주변 근육이 주로 약해지는 유전성 희귀질환으로, 다양한 유전자 돌연변이가 원인입니다.",
        "symptoms": ["어깨 및 엉덩이 주변 근육 약화", "계단 오르기 어려움", "팔 들기 어려움"],
        "gene": "CAPN3, SGCA, SGCB 등 다양",
    },
]

PATIENT_HOSPITALS = [
    {
        "name": "서울대학교병원 희귀질환센터",
        "dept": "소아신경과 · 의학유전과",
        "address": "서울특별시 종로구 대학로 101",
        "phone": "02-2072-2114",
        "note": "국내 최대 규모 희귀질환 전문 클리닉 운영. 근이영양증 다학제 클리닉 가능.",
        "type": "상급종합병원",
    },
    {
        "name": "세브란스병원 근육병 클리닉",
        "dept": "신경과 · 소아신경과",
        "address": "서울특별시 서대문구 연세로 50-1",
        "phone": "02-2228-5800",
        "note": "근육병 전문 다학제 팀 운영. 유전자 검사 및 재활 연계 가능.",
        "type": "상급종합병원",
    },
    {
        "name": "삼성서울병원 희귀질환팀",
        "dept": "신경과 · 유전학과",
        "address": "서울특별시 강남구 일원로 81",
        "phone": "02-3410-2114",
        "note": "근이영양증 유전자 분석 및 치료제 임상시험 참여 가능.",
        "type": "상급종합병원",
    },
    {
        "name": "한국희귀·필수의약품센터 상담창구",
        "dept": "희귀질환 전문 상담",
        "address": "서울특별시 서초구 방배중앙로 220",
        "phone": "1588-7595",
        "note": "진단 후 복지 혜택, 의약품 지원, 전문 병원 연계 안내를 받을 수 있습니다.",
        "type": "전문 상담기관",
    },
]
