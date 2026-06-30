import streamlit as st


def inject_styles():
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
