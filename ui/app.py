import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="RareDxAI: Rare Disease Diagnosis Support",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main-title {
        font-size: 32px;
        font-weight: 700;
        color: #1E3A8A;
        margin-bottom: 5px;
    }
    .subtitle {
        font-size: 16px;
        color: #4B5563;
        margin-bottom: 25px;
    }
    .section-header {
        font-size: 20px;
        font-weight: 600;
        color: #1F2937;
        border-left: 5px solid #3B82F6;
        padding-left: 10px;
        margin-top: 20px;
        margin-bottom: 15px;
    }
    .patient-title {
        font-size: 30px;
        font-weight: 700;
        color: #065F46;
        margin-bottom: 5px;
    }
    .patient-subtitle {
        font-size: 15px;
        color: #374151;
        margin-bottom: 25px;
    }
    .disease-card {
        background: #F0FDF4;
        border: 1px solid #86EFAC;
        border-radius: 12px;
        padding: 18px 22px;
        margin-bottom: 14px;
    }
    .disease-name {
        font-size: 18px;
        font-weight: 700;
        color: #065F46;
    }
    .disease-desc {
        font-size: 14px;
        color: #374151;
        margin-top: 4px;
    }
    .hospital-card {
        background: #EFF6FF;
        border: 1px solid #93C5FD;
        border-radius: 12px;
        padding: 16px 20px;
        margin-bottom: 12px;
    }
    .hospital-name {
        font-size: 16px;
        font-weight: 700;
        color: #1E3A8A;
    }
    .hospital-info {
        font-size: 13px;
        color: #4B5563;
        margin-top: 4px;
    }
    .nav-label {
        font-size: 12px;
        color: #9CA3AF;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 6px;
    }
    .stAlert { border-radius: 8px; }
</style>
""", unsafe_allow_html=True)

# ── 가상 데이터 ────────────────────────────────────────────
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

# 환자용 - 의심 질환 정보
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

# 환자용 - 추천 병원 (가상 데이터)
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

# ── 세션 상태 초기화 ────────────────────────────────────────
if "view_mode" not in st.session_state:
    st.session_state.view_mode = "patient"
if "clinical_note_value" not in st.session_state:
    st.session_state.clinical_note_value = ""
if "analyzed" not in st.session_state:
    st.session_state.analyzed = False
if "show_warning_popup" not in st.session_state:
    st.session_state.show_warning_popup = False


@st.dialog("⚠️ 분석 전 주의사항 안내")
def patient_warning_dialog():
    st.markdown("""
### 이 서비스를 이용하기 전에 반드시 확인해 주세요.

**1. 의료 진단 대체 불가**
본 AI 분석 결과는 희귀질환에 대한 **참고 정보**를 제공할 뿐이며, 의사의 공식 진단을 대체하지 않습니다.

**2. 전문의 상담 필수**
제공된 정보를 바탕으로 자가 진단하거나 임의로 치료를 시작하지 마시고, 반드시 **전문 의료기관의 진료**를 받으시기 바랍니다.

**3. 개인 의료 정보 입력 주의**
입력하신 증상 정보는 분석 목적으로만 사용됩니다. 주민등록번호, 보험 정보 등 민감한 개인정보는 입력하지 마세요.

**4. 연구용 프로토타입**
본 서비스는 현재 연구·시범 운영 단계이며, 분석 결과의 정확성이 보장되지 않습니다.
""")
    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ 확인했습니다, 분석 시작", type="primary", use_container_width=True):
            st.session_state.analyzed = True
            st.session_state.show_warning_popup = False
            st.rerun()
    with col2:
        if st.button("취소", use_container_width=True):
            st.session_state.show_warning_popup = False
            st.rerun()

# ── 사이드바 네비게이션 ─────────────────────────────────────
with st.sidebar:
    st.markdown("## 🧬 RareDxAI")
    st.divider()

    st.markdown('<div class="nav-label">화면 선택</div>', unsafe_allow_html=True)

    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("🙋 환자용", use_container_width=True,
                     type="primary" if st.session_state.view_mode == "patient" else "secondary"):
            st.session_state.view_mode = "patient"
            st.rerun()
    with col_b:
        if st.button("👨‍⚕️ 의사용", use_container_width=True,
                     type="primary" if st.session_state.view_mode == "doctor" else "secondary"):
            st.session_state.view_mode = "doctor"
            st.rerun()

    st.divider()
    st.markdown("### 🖥️ Backend Status")
    st.success("API Server: Connected (v1.0.0)")
    st.success("Graph Embedding: Loaded (.npy)")
    st.caption("Duration: June 9, 2026 – July 31, 2026")

    if st.session_state.view_mode == "patient":
        st.divider()
        st.info("💡 **환자·보호자용 화면**\n\nAI가 분석한 의심 질환 정보와 방문 추천 의료기관을 안내합니다.\n\n_본 정보는 참고용이며 반드시 전문의와 상담하세요._")
    else:
        st.divider()
        st.info("💡 **Clinical Decision-Support**\n\n본 시스템은 실제 임상 진단 도구가 아닌 의료진 및 연구자를 위한 연구용 프로토타입입니다.")


# ── 화면별 제목 ────────────────────────────────────────────
if st.session_state.view_mode == "patient":
    st.markdown('<div class="patient-title">🙋 RareDxAI 환자·보호자 안내 화면</div>', unsafe_allow_html=True)
    st.markdown('<div class="patient-subtitle">증상을 입력하면 AI가 의심 희귀질환 정보와 전문 의료기관을 안내해 드립니다.</div>', unsafe_allow_html=True)
else:
    st.markdown('<div class="main-title">🧬 RareDxAI: HPO-Based Rare Disease Diagnosis Support</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">환자의 임상 노트를 기반으로 Phenotype(HPO)을 추출하고, 후보 희귀질환 및 원인 유전자 우선순위를 예측합니다.</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# 환자용: 전체 너비 입력 + 결과
# ══════════════════════════════════════════════════════════════
if st.session_state.view_mode == "patient":
    st.markdown('<div class="section-header">증상 · 임상 정보 입력</div>', unsafe_allow_html=True)

    clinical_input = st.text_area(
        "증상 설명 (자유롭게 입력)",
        value=st.session_state.clinical_note_value,
        placeholder="증상, 발병 시기, 가족력 등을 자유롭게 입력하세요.\n예) 5세 남아, 심한 근육 약화, 운동 발달 지연, 종아리 근육이 비정상적으로 크게 보임",
        height=180
    )
    st.session_state.clinical_note_value = clinical_input

    if st.button("🔮 분석하기", type="primary", use_container_width=True):
        if clinical_input.strip():
            st.session_state.show_warning_popup = True

    if st.session_state.show_warning_popup:
        patient_warning_dialog()

    show_results = st.session_state.analyzed and bool(clinical_input.strip())

    st.divider()

    if not show_results:
        st.info("위에 증상을 입력하고 **분석하기** 버튼을 눌러주세요.")
    else:
        st.info("⚠️ 아래 내용은 AI 모델이 입력된 증상을 기반으로 생성한 참고 정보입니다. 반드시 전문의의 진료와 정밀 검사를 받으시기 바랍니다.")

        # ── 의심 질환 목록 ─────────────────────────
        st.markdown('<div class="section-header">AI가 분석한 의심 희귀질환</div>', unsafe_allow_html=True)

        for disease in PATIENT_DISEASES:
            prob = disease["probability"]

            st.markdown(f"""
            <div class="disease-card">
                <div class="disease-name">{disease['name']}</div>
                <div class="disease-desc">ORPHA 코드: {disease['orpha']} &nbsp;|&nbsp; 원인 유전자: {disease['gene']}</div>
            </div>
            """, unsafe_allow_html=True)

            cols = st.columns([2, 5])
            with cols[0]:
                st.metric(label="AI 예측 가능성", value=f"{prob}%")
            with cols[1]:
                st.markdown(f"**질환 설명:** {disease['summary']}")
                st.markdown("**주요 증상:** " + " · ".join(disease["symptoms"]))
            st.divider()

        # ── 추천 병원 목록 ─────────────────────────
        st.markdown('<div class="section-header">추천 전문 의료기관</div>', unsafe_allow_html=True)
        st.caption("아래 기관에서 희귀질환 전문 진료 및 유전자 검사를 받으실 수 있습니다.")

        for h in PATIENT_HOSPITALS:
            type_color = "#1E3A8A" if h["type"] == "상급종합병원" else "#065F46"
            st.markdown(f"""
            <div class="hospital-card">
                <div class="hospital-name">🏥 {h['name']} &nbsp;<span style="font-size:12px;color:{type_color};background:#DBEAFE;padding:2px 8px;border-radius:99px;">{h['type']}</span></div>
                <div class="hospital-info">
                    <b>진료과:</b> {h['dept']}<br>
                    <b>주소:</b> {h['address']}<br>
                    <b>전화:</b> {h['phone']}<br>
                    <b>안내:</b> {h['note']}
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("""
        **도움이 되는 자료**
        - 한국희귀질환재단: [www.krdf.or.kr](https://www.krdf.or.kr)
        - 국가희귀질환 헬프라인: **1588-7595** (평일 9~18시)
        - Orphanet (국제 희귀질환 정보): [www.orpha.net](https://www.orpha.net)
        """)


# ══════════════════════════════════════════════════════════════
# 의사용 화면: 상단 2컬럼(1·2번) + 하단 3번
# ══════════════════════════════════════════════════════════════
else:
    doc_col1, doc_col2 = st.columns([1, 1], gap="large")

    with doc_col1:
        st.markdown('<div class="section-header">1. 증상 · 임상 정보 입력</div>', unsafe_allow_html=True)

        if st.button("Load Sample Clinical Note (Duchenne MD Case)"):
            st.session_state.clinical_note_value = SAMPLE_CLINICAL_NOTE
            st.rerun()

        clinical_input = st.text_area(
            "Clinical Note (자연어 기록)",
            value=st.session_state.clinical_note_value,
            placeholder="환자의 증상, 가족력, 진료 기록 등을 입력하세요...",
            height=180
        )
        st.session_state.clinical_note_value = clinical_input

        if st.button("🔮 Analyze & Prioritize Diagnosis", type="primary", use_container_width=True):
            if clinical_input.strip():
                st.session_state.analyzed = True

    show_results = st.session_state.analyzed and bool(st.session_state.clinical_note_value.strip())

    with doc_col2:
        st.markdown('<div class="section-header">2. Extracted Phenotypes (HPO Mapping)</div>', unsafe_allow_html=True)

        if show_results:
            hpo_df = pd.DataFrame(MOCK_HPO_TERMS)
            st.dataframe(
                hpo_df,
                column_config={
                    "Score": st.column_config.ProgressColumn("Extraction Confidence", min_value=0, max_value=1, format="%.2f")
                },
                use_container_width=True,
                hide_index=True
            )
            st.caption("✨ NLP 모델(RareArena RDC 기반)이 자연어 기록에서 표준 HPO ID를 올바르게 매핑했습니다.")
        else:
            st.info("좌측에서 임상 노트를 입력하고 분석 버튼을 누르면 HPO ID 표준화 결과가 표시됩니다.")

    st.divider()

    if show_results:
        st.markdown('<div class="section-header">3. AI Diagnosis & Gene Prioritization Results</div>', unsafe_allow_html=True)

        res_col1, res_col2 = st.columns([1, 1], gap="large")

        with res_col1:
            st.subheader("🏆 Candidate Rare Diseases Top-3")
            fig_disease = px.bar(
                MOCK_DISEASES,
                x="Probability (%)",
                y="Disease Name (ORPHA Code)",
                orientation='h',
                text="Probability (%)",
                color="Probability (%)",
                color_continuous_scale="Blugrn",
                range_x=[0, 100]
            )
            fig_disease.update_traces(texttemplate='%{text:.1f}%', textposition='inside')
            fig_disease.update_layout(
                yaxis={'categoryorder': 'total ascending', 'title': None},
                xaxis_title="Diagnostic Probability (%)",
                height=300,
                margin=dict(l=20, r=20, t=20, b=20),
                showlegend=False,
                coloraxis_showscale=False
            )
            st.plotly_chart(fig_disease, use_container_width=True)
            st.table(MOCK_DISEASES)

        with res_col2:
            st.subheader("🧬 Candidate Genes Top-10")
            fig_gene = go.Figure()
            fig_gene.add_trace(go.Scatter(
                x=MOCK_GENES["Gene Symbol"],
                y=MOCK_GENES["Prioritization Score"],
                mode='lines+markers',
                marker=dict(size=10, color='#1E3A8A'),
                line=dict(color='#3B82F6', width=3),
                text=MOCK_GENES["Evidence Level"],
                hovertemplate="<b>Gene:</b> %{x}<br><b>Score:</b> %{y}<br><b>Evidence:</b> %{text}<extra></extra>"
            ))
            fig_gene.update_layout(
                title=None,
                xaxis_title="Gene Symbol",
                yaxis_title="Graph Learning Prioritization Score",
                height=300,
                margin=dict(l=20, r=20, t=40, b=20),
                yaxis=dict(range=[0, 1.1])
            )
            st.plotly_chart(fig_gene, use_container_width=True)

            st.dataframe(
                MOCK_GENES,
                column_config={
                    "Prioritization Score": st.column_config.NumberColumn("Score", format="%.2f"),
                    "Evidence Level": st.column_config.SelectboxColumn("Evidence Level", options=["Strong", "Moderate", "Limited"])
                },
                use_container_width=True,
                hide_index=True
            )
    else:
        st.warning("좌측에서 임상 노트를 입력하고 분석 버튼을 누르면 AI 모델 기반 진단 결과 리포트가 시각화됩니다.")
