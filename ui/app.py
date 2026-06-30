# app.py
# maked by RareDxAI Team
# RareDxAI Streamlit Demo

"""
    희귀질환 진단 지원 시스템 데모

    - 환자용 화면
    : 증상을 입력하면 AI가 의심 질환과 추천 병원을 안내

    - 의사용 화면
    : Clinical Note → HPO 추출 → 질환 및 유전자 우선순위 시각화
"""

import streamlit as st

from components.sidebar import render_sidebar
from styles import inject_styles
from views.doctor import render_doctor_view
from views.patient import render_patient_view

st.set_page_config(
    page_title="RareDxAI: Rare Disease Diagnosis Support",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

inject_styles()

if "view_mode" not in st.session_state:
    st.session_state.view_mode = "patient"
if "clinical_note_value" not in st.session_state:
    st.session_state.clinical_note_value = ""
if "analyzed" not in st.session_state:
    st.session_state.analyzed = False
if "show_warning_popup" not in st.session_state:
    st.session_state.show_warning_popup = False

render_sidebar()

if st.session_state.view_mode == "patient":
    render_patient_view()
else:
    render_doctor_view()
