# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import streamlit as st
import speech_recognition as sr
from streamlit_js_eval import streamlit_js_eval
from ui_design import (
    apply_custom_ui, show_scanning_animation, speak_welcome,
    show_access_granted, show_access_denied,
    show_terminal_output, show_terminal_error, show_waveform
)

st.set_page_config(page_title="Voice Terminal", layout="centered")
apply_custom_ui()

# Session state
if "voice_text" not in st.session_state:
    st.session_state.voice_text = ""
if "secret_key" not in st.session_state:
    st.session_state.secret_key = False
if "recording" not in st.session_state:
    st.session_state.recording = False

# Secret key detector
if not st.session_state.secret_key:
    secret_key_detected = streamlit_js_eval(
        js_expressions="""
        new Promise((resolve) => {
            window.parent.document.addEventListener('keydown', function handler(e) {
                if (e.key === 's' || e.key === 'S') {
                    window.parent.document.removeEventListener('keydown', handler);
                    resolve('yes');
                }
            });
        })
        """,
        key="secret_key_detect"
    )
    if secret_key_detected == "yes":
        st.session_state.secret_key = True

# Waveform — active when recording
show_waveform(active=st.session_state.recording)

# Audio input
audio_data = st.audio_input("🎙 INITIALIZE VOICE SCAN")

if audio_data:
    st.session_state.recording = True
    show_scanning_animation()
    with open("temp.wav", "wb") as f:
        f.write(audio_data.getbuffer())
    recognizer = sr.Recognizer()
    with sr.AudioFile("temp.wav") as source:
        audio = recognizer.record(source)
        try:
            text = recognizer.recognize_google(audio)
            st.session_state.voice_text = text.lower().strip()
            st.session_state.recording = False
            show_terminal_output(st.session_state.voice_text)
        except:
            st.session_state.recording = False
            show_terminal_error("VOICE SIGNAL INSUFFICIENT — RETRY AUTHENTICATION")

st.write("")

if st.button("🚀 VERIFY SYSTEM ACCESS"):
    if not st.session_state.voice_text:
        show_terminal_error("ERROR 400 — NO BIOMETRIC INPUT DETECTED")
    elif not st.session_state.secret_key:
        show_access_denied("PHYSICAL KEY MISMATCH")
    elif st.session_state.voice_text == "hello chitti unlock":
        show_access_granted()
        speak_welcome()
        st.session_state.authenticated = True
        st.switch_page("pages/dashboard.py")
    else:
        show_access_denied("UNAUTHORIZED VOICE COMMAND")

    st.session_state.secret_key = False
    st.session_state.voice_text = ""
    st.session_state.recording = False