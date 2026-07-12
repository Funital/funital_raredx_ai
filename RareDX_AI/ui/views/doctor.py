import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from data import MOCK_DISEASES, MOCK_GENES, MOCK_HPO_TERMS, SAMPLE_CLINICAL_NOTE


def render_doctor_view():
    st.markdown('<div class="main-title">🧬 RareDxAI: HPO-Based Rare Disease Diagnosis Support</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">환자의 임상 노트를 기반으로 Phenotype(HPO)을 추출하고, 후보 희귀질환 및 원인 유전자 우선순위를 예측합니다.</div>', unsafe_allow_html=True)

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
        _render_diagnosis_results()
    else:
        st.warning("좌측에서 임상 노트를 입력하고 분석 버튼을 누르면 AI 모델 기반 진단 결과 리포트가 시각화됩니다.")

    st.divider()
    _render_neo4j_graph_section(show_results)


def _render_neo4j_graph_section(show_results: bool):
    st.markdown('<div class="section-header">4. Knowledge Graph (Neo4j)</div>', unsafe_allow_html=True)
    st.markdown(
        '<p style="color:#4B5563;font-size:14px;margin-bottom:16px;">'
        'HPO 표현형 · 질환 · 유전자 · 변이 간의 연관 관계를 Neo4j 지식 그래프로 시각화합니다.'
        '</p>',
        unsafe_allow_html=True
    )

    if show_results:
        st.markdown(
            """
            <div class="neo4j-graph-container">
                <div class="neo4j-graph-placeholder">
                    <div style="font-size:48px;margin-bottom:12px;">🔗</div>
                    <div style="font-size:16px;font-weight:600;color:#1E3A8A;margin-bottom:6px;">
                        Neo4j Knowledge Graph
                    </div>
                    <div style="font-size:13px;color:#6B7280;">
                        HPO → Disease → Gene → Variant 연관 그래프가 이곳에 렌더링됩니다.
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            """
            <div class="neo4j-graph-container neo4j-graph-inactive">
                <div class="neo4j-graph-placeholder">
                    <div style="font-size:40px;margin-bottom:10px;opacity:0.4;">🔗</div>
                    <div style="font-size:14px;color:#9CA3AF;">
                        임상 노트를 분석하면 지식 그래프가 표시됩니다.
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


def _render_diagnosis_results():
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
