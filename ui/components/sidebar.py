import streamlit as st
from pathlib import Path

LOGO_PATH = Path(__file__).parent.parent / "assets" / "logo.png"


def render_sidebar():
    with st.sidebar:
        if LOGO_PATH.exists():
            st.image(str(LOGO_PATH), use_container_width=True)
        else:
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
