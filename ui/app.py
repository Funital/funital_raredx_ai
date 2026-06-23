import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import random

# 1. 페이지 기본 설정 및 테마 (AI Healthcare 느낌의 깔끔한 블루/실버 톤)
st.set_page_config(
    page_title="RareDxAI: Rare Disease Diagnosis Support Support",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Professional UI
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
    .stAlert {
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

# 2. 사이드바 구성 (프로젝트 정보 및 가상의 API 연결 상태)
with st.sidebar:
    st.markdown("## 🧬 RareDxAI System")
    st.info("💡 **Clinical Decision-Support Concept Prototype**\n\n본 시스템은 실제 임상 진단 도구가 아닌 의료진 및 연구자를 위한 연구용 프로토타입입니다.")
    st.divider()
    st.markdown("### 🖥️ Backend Status")
    st.success("API Server: Connected (v1.0.0)")
    st.success("Graph Embedding: Loaded (.npy)")
    st.caption("Duration: June 9, 2026 – July 31, 2026")

# 3. 메인 타이틀 영역
st.markdown('<div class="main-title">🧬 RareDxAI: HPO-Based Rare Disease Diagnosis Support</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">환자의 임상 노트를 기반으로 Phenotype(HPO)을 추출하고, 후보 희귀질환 및 원인 유전자 우선순위를 예측합니다.</div>', unsafe_allow_html=True)

# 4. 가상 데이터 정의 (데모 화면용 데이터)
SAMPLE_CLINICAL_NOTE = """Patient is a 5-year-old male presenting with severe muscle weakness, delayed motor development, and mild intellectual disability. Physical examination noted calf muscle pseudohypertrophy. Serum creatine kinase (CK) levels are significantly elevated."""

MOCK_HPO_TERMS = [
    {"HPO ID": "HP:0001324", "Phenotype": "Muscle weakness (근육 약화)", "Score": 0.95},
    {"HPO ID": "HP:0002188", "Phenotype": "Delayed motor development (운동 발달 지연)", "Score": 0.89},
    {"HPO ID": "HP:0001249", "Phenotype": "Intellectual disability (지적 장애)", "Score": 0.72},
    {"HPO ID": "HP:0003707", "Phenotype": "Calf muscle pseudohypertrophy (종아리 근육 가성비대)", "Score": 0.98},
]

MOCK_DISEASES = pd.DataFrame({
    "Disease Name (ORPHA Code)": ["Duchenne muscular dystrophy (ORPHA:98895)", "Becker muscular dystrophy (ORPHA:98896)", "Limb-girdle muscular dystrophy (ORPHA:204)"],
    "Probability (%)": [88.5, 62.1, 35.4],
    "Matching HPO Count": [4, 3, 2]
})

MOCK_GENES = pd.DataFrame({
    "Gene Symbol": ["DMD", "EMD", "LMNA", "CAPN3", "SGCG", "SGCA", "SGCB", "SGCD", "TCAP", "TRIM32"],
    "Prioritization Score": [0.99, 0.76, 0.68, 0.55, 0.49, 0.42, 0.38, 0.35, 0.28, 0.21],
    "Evidence Level": ["Strong", "Moderate", "Moderate", "Limited", "Limited", "Limited", "Limited", "Limited", "Limited", "Limited"]
})

# 5. UI Layout - 2단 구성 (상단: 입력 및 HPO 추출, 하단: AI 예측 결과)
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown('<div class="section-header">1. Patient Clinical Note Input</div>', unsafe_allow_html=True)
    
    # 샘플 채우기 버튼
    if st.button("Load Sample Clinical Note (Duchenne MD Case)"):
        clinical_input = st.text_area("Clinical Note (자연어 기록)", value=SAMPLE_CLINICAL_NOTE, height=180)
    else:
        clinical_input = st.text_area("Clinical Note (자연어 기록)", value="", placeholder="환자의 증상, 가족력, 진료 기록 등을 입력하세요...", height=180)
        
    predict_button = st.button("🔮 Analyze & Prioritize Diagnosis", type="primary", use_container_width=True)

with col2:
    st.markdown('<div class="section-header">2. Extracted Phenotypes (HPO Mapping)</div>', unsafe_allow_html=True)
    
    if predict_button or clinical_input == SAMPLE_CLINICAL_NOTE:
        # HPO 추출 결과를 테이블 형태로 시각화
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
        st.info("왼쪽에서 임상 노트를 입력하고 분석 버튼을 누르면 HPO ID 표준화 결과가 표시됩니다.")

st.divider()

# 6. 예측 결과 대시보드 레이아웃 (버튼이 눌렸거나 샘플이 입력되어 있을 때 노출)
if predict_button or (clinical_input == SAMPLE_CLINICAL_NOTE):
    st.markdown('<div class="section-header">3. AI Diagnosis & Gene Prioritization Results</div>', unsafe_allow_html=True)
    
    res_col1, res_col2 = st.columns([1, 1], gap="large")
    
    with res_col1:
        st.subheader("🏆 Candidate Rare Diseases Top-3")
        
        # 질환 확률 그래프 (Plotly Bar Chart)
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
            yaxis={'categoryorder':'total ascending', 'title': None},
            xaxis_title="Diagnostic Probability (%)",
            height=300,
            margin=dict(l=20, r=20, t=20, b=20),
            showlegend=False,
            coloraxis_showscale=False
        )
        st.plotly_chart(fig_disease, use_container_width=True)
        
        # 상세 데이터 테이블
        st.table(MOCK_DISEASES)

    with res_col2:
        st.subheader("🧬 Candidate Genes Top-10")
        
        # 유전자 스코어 그래프 (Plotly Line + Marker)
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
        
        # 인터랙티브 데이터 테이블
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
    st.warning("상단의 분석 프로세스를 먼저 진행하시면 AI 모델 기반 진단 결과 리포트가 시각화됩니다.")