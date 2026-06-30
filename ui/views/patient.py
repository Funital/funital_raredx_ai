import streamlit as st
from data import PATIENT_DISEASES, PATIENT_HOSPITALS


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


def render_patient_view():
    st.markdown('<div class="patient-title">🙋 RareDxAI 환자·보호자 안내 화면</div>', unsafe_allow_html=True)
    st.markdown('<div class="patient-subtitle">증상을 입력하면 AI가 의심 희귀질환 정보와 전문 의료기관을 안내해 드립니다.</div>', unsafe_allow_html=True)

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
        return

    st.info("⚠️ 아래 내용은 AI 모델이 입력된 증상을 기반으로 생성한 참고 정보입니다. 반드시 전문의의 진료와 정밀 검사를 받으시기 바랍니다.")

    _render_disease_list()
    _render_hospital_list()
    _render_resources()


def _render_disease_list():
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


def _render_hospital_list():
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


def _render_resources():
    st.markdown("---")
    st.markdown("""
**도움이 되는 자료**
- 한국희귀질환재단: [www.krdf.or.kr](https://www.krdf.or.kr)
- 국가희귀질환 헬프라인: **1588-7595** (평일 9~18시)
- Orphanet (국제 희귀질환 정보): [www.orpha.net](https://www.orpha.net)
""")
