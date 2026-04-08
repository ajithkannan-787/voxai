# -*- coding: utf-8 -*-
import streamlit as st
import base64
from gtts import gTTS
import os

def apply_custom_ui():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Rajdhani:wght@400;600;700&display=swap');

    * { margin: 0; padding: 0; box-sizing: border-box; }

    html, body, .stApp {
        font-family: 'Rajdhani', sans-serif;
        color: #fff;
    }

    /* -- Animated Gradient Background -- */
    #animated-bg {
        position: fixed;
        inset: 0;
        z-index: 0;
        background: linear-gradient(-45deg, #0a0a0f, #0d1f2d, #0f2a3d, #001a2e, #0a0a0f, #0d1f2d);
        background-size: 400% 400%;
        animation: gradientMove 8s ease infinite;
        pointer-events: none;
    }
    @keyframes gradientMove {
        0%   { background-position: 0% 50%; }
        50%  { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    html, body, .stApp { background: transparent !important; }
    .block-container { position: relative; z-index: 1; }

    #MainMenu, footer, header { visibility: hidden; }

    .block-container {
        max-width: 580px !important;
        padding: 2.5rem 1.5rem !important;
        margin: auto !important;
    }

    /* -- Header -- */
    .app-header {
        text-align: center;
        margin-bottom: 28px;
    }
    .app-header .title {
        font-family: 'Share Tech Mono', monospace;
        font-size: 1.5rem;
        letter-spacing: 5px;
        color: #ffffff;
        text-shadow: 0 0 12px #00dbdeaa;
        text-transform: uppercase;
    }
    .app-header .sub {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.7rem;
        letter-spacing: 3px;
        color: #00dbde99;
        margin-top: 6px;
    }
    .neon-line {
        height: 1px;
        background: linear-gradient(to right, transparent, #00dbde, transparent);
        margin: 14px 0 24px;
    }

    /* -- Waveform animation -- */
    .waveform-container {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 4px;
        height: 56px;
        margin: 16px 0;
    }
    .waveform-container .bar {
        width: 4px;
        border-radius: 4px;
        background: linear-gradient(to top, #00dbde, #ffffff);
        animation: wavePulse 1.2s ease-in-out infinite;
        box-shadow: 0 0 6px #00dbde88;
    }
    .waveform-container.active .bar {
        background: linear-gradient(to top, #00dbde, #00ff88);
        box-shadow: 0 0 10px #00dbdecc;
    }
    .waveform-container .bar:nth-child(1)  { animation-delay: 0.0s; height: 12px; }
    .waveform-container .bar:nth-child(2)  { animation-delay: 0.1s; height: 20px; }
    .waveform-container .bar:nth-child(3)  { animation-delay: 0.2s; height: 30px; }
    .waveform-container .bar:nth-child(4)  { animation-delay: 0.3s; height: 40px; }
    .waveform-container .bar:nth-child(5)  { animation-delay: 0.4s; height: 50px; }
    .waveform-container .bar:nth-child(6)  { animation-delay: 0.3s; height: 40px; }
    .waveform-container .bar:nth-child(7)  { animation-delay: 0.2s; height: 50px; }
    .waveform-container .bar:nth-child(8)  { animation-delay: 0.1s; height: 36px; }
    .waveform-container .bar:nth-child(9)  { animation-delay: 0.2s; height: 44px; }
    .waveform-container .bar:nth-child(10) { animation-delay: 0.3s; height: 30px; }
    .waveform-container .bar:nth-child(11) { animation-delay: 0.4s; height: 50px; }
    .waveform-container .bar:nth-child(12) { animation-delay: 0.3s; height: 38px; }
    .waveform-container .bar:nth-child(13) { animation-delay: 0.2s; height: 48px; }
    .waveform-container .bar:nth-child(14) { animation-delay: 0.1s; height: 30px; }
    .waveform-container .bar:nth-child(15) { animation-delay: 0.0s; height: 20px; }
    .waveform-container .bar:nth-child(16) { animation-delay: 0.1s; height: 12px; }

    @keyframes wavePulse {
        0%, 100% { transform: scaleY(0.4); opacity: 0.5; }
        50%       { transform: scaleY(1);   opacity: 1; }
    }

    /* -- Terminal output box -- */
    .terminal-box {
        background: #00000033;
        border: 1px solid #00dbde44;
        border-left: 3px solid #00dbde;
        border-radius: 8px;
        padding: 14px 18px;
        margin: 12px 0;
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.8rem;
        line-height: 2;
        backdrop-filter: blur(4px);
    }
    .t-line { color: #00dbde88; display: block; }
    .t-line:nth-child(1) { animation: fadeIn 0.2s ease forwards; opacity: 0; }
    .t-line:nth-child(2) { animation: fadeIn 0.2s 0.3s ease forwards; opacity: 0; }
    .t-line:nth-child(3) { animation: fadeIn 0.2s 0.5s ease forwards; opacity: 0; }
    .t-line:nth-child(4) { animation: fadeIn 0.2s 0.7s ease forwards; opacity: 0; }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateX(-6px); }
        to   { opacity: 1; transform: translateX(0); }
    }
    .t-cmd { color: #ffffff; font-size: 0.95rem; text-shadow: 0 0 8px #00dbde; }
    .t-ok  { color: #00ff88 !important; }
    .t-err { color: #ff4455 !important; }

    /* -- Scan bar -- */
    .scan-box {
        position: relative; height: 44px;
        border: 1px solid #00dbde33;
        border-radius: 8px; overflow: hidden;
        background: #00000022;
        backdrop-filter: blur(4px);
        margin-bottom: 12px;
    }
    .scan-line {
        width: 100%; height: 2px;
        background: linear-gradient(to right, transparent, #00dbde, transparent);
        position: absolute;
        animation: scanMove 1s linear infinite;
        box-shadow: 0 0 10px #00dbde;
    }
    @keyframes scanMove { 0% { top: 0; } 100% { top: 100%; } }
    .scan-text {
        text-align: center;
        font-family: 'Share Tech Mono', monospace;
        font-size: 10px; color: #00dbde;
        letter-spacing: 3px; padding-top: 13px;
    }

    /* -- Status cards -- */
    .status-granted {
        background: #00ff8815;
        border: 1px solid #00ff8866;
        border-radius: 10px;
        padding: 22px;
        text-align: center;
        animation: fadeInUp 0.4s ease;
        backdrop-filter: blur(6px);
    }
    .status-denied {
        background: #ff003315;
        border: 1px solid #ff003366;
        border-radius: 10px;
        padding: 22px;
        text-align: center;
        animation: fadeInUp 0.4s ease, flashRed 0.3s ease;
        backdrop-filter: blur(6px);
    }
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(10px); }
        to   { opacity: 1; transform: translateY(0); }
    }
    @keyframes flashRed {
        0%,100% { background: #ff003315; }
        50%     { background: #ff003330; }
    }
    .s-icon { font-size: 2.2rem; display: block; margin-bottom: 8px; }
    .s-main {
        font-family: 'Share Tech Mono', monospace;
        font-size: 1rem; letter-spacing: 4px;
        display: block; margin-bottom: 4px;
    }
    .s-sub {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.65rem; letter-spacing: 2px;
        opacity: 0.6; display: block;
    }
    .granted .s-main { color: #00ff88; text-shadow: 0 0 10px #00ff88; }
    .denied  .s-main { color: #ff4455; text-shadow: 0 0 10px #ff4455; }

    /* -- Button -- */
    .stButton > button {
        background: linear-gradient(90deg, #00dbde, #2b5876) !important;
        color: #fff !important;
        border: none !important;
        border-radius: 8px !important;
        height: 50px !important;
        font-family: 'Share Tech Mono', monospace !important;
        font-size: 0.82rem !important;
        letter-spacing: 3px !important;
        width: 100% !important;
        transition: all 0.3s !important;
        box-shadow: 0 4px 15px #00dbde33 !important;
    }
    .stButton > button:hover {
        box-shadow: 0 6px 25px #00dbde66 !important;
        transform: translateY(-1px) !important;
    }
    </style>
    """, unsafe_allow_html=True)

    # Inject animated background div
    st.markdown("""
    <div id="animated-bg"></div>
    <script>
    (function() {
        var el = window.parent.document.getElementById('animated-bg-fixed');
        if (!el) {
            el = window.parent.document.createElement('div');
            el.id = 'animated-bg-fixed';
            el.style.cssText = 'position:fixed;inset:0;z-index:0;pointer-events:none;background:linear-gradient(-45deg,#0a0a0f,#0d1f2d,#0f2a3d,#001a2e,#0a0a0f,#0d1f2d);background-size:400% 400%;animation:gradientMove 8s ease infinite;';
            window.parent.document.body.prepend(el);
            var style = window.parent.document.createElement('style');
            style.textContent = '@keyframes gradientMove{0%{background-position:0% 50%;}50%{background-position:100% 50%;}100%{background-position:0% 50%;}}';
            window.parent.document.head.appendChild(style);
        }
    })();
    </script>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="app-header">
        <div class="title">&#128737; Voice Security Terminal</div>
        <div class="sub">[ BIOMETRIC AUTHENTICATION SYSTEM - CLASSIFIED ]</div>
    </div>
    <div class="neon-line"></div>
    """, unsafe_allow_html=True)


def show_waveform(active=False):
    cls = "waveform-container active" if active else "waveform-container"
    bars = "".join(['<div class="bar"></div>' for _ in range(16)])
    st.markdown(f'<div class="{cls}">{bars}</div>', unsafe_allow_html=True)


def show_scanning_animation():
    st.markdown("""
    <div class="scan-box">
        <div class="scan-line"></div>
        <div class="scan-text">* ANALYZING VOICE WAVEFORM - PLEASE WAIT...</div>
    </div>
    """, unsafe_allow_html=True)


def show_terminal_output(voice_text):
    st.markdown(f"""
    <div class="terminal-box">
        <span class="t-line">&#9654; SYSTEM  :: VOICE INPUT RECEIVED</span>
        <span class="t-line">&#9654; PARSER  :: DECODING AUDIO PATTERN...</span>
        <span class="t-line">&#9654; COMMAND :: <span class="t-cmd">"{voice_text.upper()}"</span></span>
        <span class="t-line t-ok">&#9654; STATUS  :: PATTERN LOCKED - READY FOR VERIFICATION</span>
    </div>
    """, unsafe_allow_html=True)


def show_terminal_error(msg):
    st.markdown(f"""
    <div class="terminal-box">
        <span class="t-line t-err">&#9654; ERROR :: {msg}</span>
    </div>
    """, unsafe_allow_html=True)


def show_access_granted():
    st.markdown("""
    <div class="status-granted granted">
        <span class="s-icon">&#128275;</span>
        <span class="s-main">* ACCESS GRANTED *</span>
        <span class="s-sub">IDENTITY VERIFIED - WELCOME BACK, COMMANDER</span>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""<script>
    (function(){
        const ctx = new (window.AudioContext||window.webkitAudioContext)();
        [523,659,784].forEach((f,i)=>{
            const o=ctx.createOscillator(),g=ctx.createGain();
            o.connect(g);g.connect(ctx.destination);
            o.frequency.value=f;o.type='sine';
            g.gain.setValueAtTime(0.25,ctx.currentTime+i*0.15);
            g.gain.exponentialRampToValueAtTime(0.001,ctx.currentTime+i*0.15+0.4);
            o.start(ctx.currentTime+i*0.15);o.stop(ctx.currentTime+i*0.15+0.5);
        });
    })();
    </script>""", unsafe_allow_html=True)


def show_access_denied(reason="UNAUTHORIZED"):
    st.markdown(f"""
    <div class="status-denied denied">
        <span class="s-icon">&#128274;</span>
        <span class="s-main">&#10006; ACCESS DENIED</span>
        <span class="s-sub">ERROR 403 - {reason} - INCIDENT LOGGED</span>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""<script>
    (function(){
        const ctx = new (window.AudioContext||window.webkitAudioContext)();
        [200,150].forEach((f,i)=>{
            const o=ctx.createOscillator(),g=ctx.createGain();
            o.connect(g);g.connect(ctx.destination);
            o.frequency.value=f;o.type='sawtooth';
            g.gain.setValueAtTime(0.35,ctx.currentTime+i*0.2);
            g.gain.exponentialRampToValueAtTime(0.001,ctx.currentTime+i*0.2+0.3);
            o.start(ctx.currentTime+i*0.2);o.stop(ctx.currentTime+i*0.2+0.35);
        });
    })();
    </script>""", unsafe_allow_html=True)


def speak_welcome():
    try:
        upload_path = "/mnt/user-data/uploads/welcome.mp3"
        mp3_path = "welcome.mp3"
        if os.path.exists(upload_path):
            with open(upload_path, "rb") as f:
                data = f.read()
        else:
            text = "Vanthuteengala Yajaman, ungalukkaaga kaathirukkiraen."
            tts = gTTS(text=text, lang='ta')
            tts.save(mp3_path)
            with open(mp3_path, "rb") as f:
                data = f.read()
        b64 = base64.b64encode(data).decode()
        st.markdown(
            f'<audio autoplay><source src="data:audio/mp3;base64,{b64}" type="audio/mp3"></audio>',
            unsafe_allow_html=True
        )
    except:
        pass