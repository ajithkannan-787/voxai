# -*- coding: utf-8 -*-
"""
VoxAI - main.py
Entry point: Voice Lock gate &rarr; Dashboard &rarr; 5 modules
Run: streamlit run main.py
"""
import streamlit as st

# -- PAGE CONFIG -------------------------------------------
st.set_page_config(
    page_title="VoxAI",
    page_icon="&#128737;",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -- NAVIGATION --------------------------------------------
pg = st.navigation(
    [
        st.Page("voice_lock/app.py",            title="&#128737; Voice Lock",      url_path="lock"),
        st.Page("pages/dashboard.py",           title="&#127968; Dashboard",        url_path="dashboard"),
        st.Page("ai_voice_detector/app.py",     title="&#128269; AI Detector",      url_path="ai-detector"),
        st.Page("baby_cry/app.py",              title="&#128118; Baby Cry",         url_path="baby-cry"),
        st.Page("stress_detector/app.py",       title="&#129496; Stress Detector",  url_path="stress"),
        st.Page("voice_changer/voice_app.py",   title="&#127897; Voice Changer",    url_path="voice-changer"),
    ],
    position="hidden",  # sidebar hidden - navigation via session state
)

pg.run()
