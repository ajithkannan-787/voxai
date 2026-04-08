# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import streamlit as _si
if _si.session_state.get("_pg")!="sd": _si.session_state["result"]=None;_si.session_state["_pg"]="sd"

import streamlit.components.v1 as _cbg
_cbg.html('<html><head><style>*{margin:0;padding:0}body{width:0;height:0;overflow:hidden}</style></head><body><script>(function(){var doc=window.parent.document,par=window.parent;var og=doc.getElementById("__vo_gw");if(og){og.style.left="-999px";og.style.top="-999px";}if(doc.__m_cleanup)doc.__m_cleanup();var cv=doc.getElementById("__sp_cv");if(!cv){cv=doc.createElement("canvas");cv.id="__sp_cv";cv.style.cssText="position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:999";doc.body.appendChild(cv);}cv.width=par.innerWidth||1400;cv.height=par.innerHeight||900;var ctx=cv.getContext("2d");var COLS=["#818cf8","#a5b4fc","#c4b5fd","#e0e7ff","#6ee7f7","#ffffff"];var sparks=[],rings=[];var running=true,lx=-1,ly=-1;function onMove(e){var dx=e.clientX-lx,dy=e.clientY-ly,spd=Math.sqrt(dx*dx+dy*dy);lx=e.clientX;ly=e.clientY;var n=Math.min(9,Math.floor(spd/4)+2);for(var i=0;i<n;i++){var t=Math.min(1,spd/80);sparks.push({x:e.clientX+(Math.random()-0.5)*6,y:e.clientY+(Math.random()-0.5)*6,vx:(Math.random()-0.5)*5+dx*0.08,vy:(Math.random()-0.5)*5+dy*0.08-1.5,r:Math.random()*2.5+0.6,a:0.8+t*0.2,glow:6+t*10,c:COLS[Math.floor(Math.random()*COLS.length)]});}if(Math.random()>0.65){rings.push({x:e.clientX,y:e.clientY,r:3,a:0.6,c:COLS[Math.floor(Math.random()*3)]});}}doc.addEventListener("mousemove",onMove);function loop(){if(!running)return;ctx.clearRect(0,0,cv.width,cv.height);for(var i=rings.length-1;i>=0;i--){var rg=rings[i];rg.r+=2.5;rg.a-=0.04;if(rg.a<=0){rings.splice(i,1);continue;}ctx.beginPath();ctx.arc(rg.x,rg.y,rg.r,0,Math.PI*2);ctx.strokeStyle=rg.c;ctx.globalAlpha=rg.a;ctx.lineWidth=1.5;ctx.shadowColor=rg.c;ctx.shadowBlur=8;ctx.stroke();ctx.globalAlpha=1;}for(var i=sparks.length-1;i>=0;i--){var s=sparks[i];s.x+=s.vx;s.y+=s.vy;s.vy+=0.1;s.vx*=0.98;s.a-=0.024;s.r*=0.97;if(s.a<=0){sparks.splice(i,1);continue;}ctx.beginPath();ctx.arc(s.x,s.y,s.r,0,Math.PI*2);ctx.fillStyle=s.c;ctx.globalAlpha=s.a;ctx.shadowColor=s.c;ctx.shadowBlur=s.glow;ctx.fill();ctx.globalAlpha=1;}requestAnimationFrame(loop);}loop();doc.__m_cleanup=function(){running=false;doc.removeEventListener("mousemove",onMove);var el=doc.getElementById("__sp_cv");if(el)el.remove();};window.addEventListener("unload",function(){if(doc.__m_cleanup)doc.__m_cleanup();});})();</script></body></html>', height=1, scrolling=False)


import streamlit as _stn
_stn.markdown("""<style>
div[data-testid="stButton"].vo-d>button{
    background:rgba(34,211,238,0.07)!important;
    border:1px solid rgba(34,211,238,0.5)!important;
    color:#22d3ee!important;border-radius:99px!important;
    font-family:monospace!important;font-size:0.6rem!important;
    letter-spacing:1.5px!important;padding:7px 22px!important;
    white-space:nowrap!important;width:auto!important;
}
div[data-testid="stButton"].vo-l>button{
    background:rgba(248,113,113,0.06)!important;
    border:1px solid rgba(248,113,113,0.4)!important;
    color:rgba(248,113,113,0.85)!important;border-radius:99px!important;
    font-family:monospace!important;font-size:0.6rem!important;
    letter-spacing:1.5px!important;padding:7px 22px!important;
    white-space:nowrap!important;width:auto!important;
}
div[data-testid="stButton"].vo-d>button:hover{box-shadow:0 0 14px rgba(34,211,238,0.3)!important;}
div[data-testid="stButton"].vo-l>button:hover{border-color:#f87171!important;color:#f87171!important;}
</style>""", unsafe_allow_html=True)
_sp, _nd, _nl = _stn.columns([4, 1.6, 1])
with _nd:
    _stn.markdown('<div class="vo-d">', unsafe_allow_html=True)
    if _stn.button("DASHBOARD", key="vo_d"):
        _stn.switch_page("pages/dashboard.py")
    _stn.markdown('</div>', unsafe_allow_html=True)
with _nl:
    _stn.markdown('<div class="vo-l">', unsafe_allow_html=True)
    if _stn.button("LOCK", key="vo_l"):
        _stn.session_state.authenticated = False
        _stn.switch_page("voice_lock/app.py")
    _stn.markdown('</div>', unsafe_allow_html=True)


import streamlit as st
import streamlit.components.v1 as components
import random
from questions import VOICE_PROMPTS

# -- PAGE CONFIG -------------------------------------------
st.set_page_config(
    page_title="Stress Detector",
    page_icon="🧘",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# -- SESSION STATE -----------------------------------------
for key, val in {
    "page":            "welcome",   # welcome→voice→questions→analyzing→result→solutions
    "dark_mode":       False,
    "api_key":         "",
    "voice_bytes":     None,
    "voice_mime":      "audio/wav",
    "recorded_bytes":  None,
    "file_bytes":      None,
    "file_name":       "",
    "file_mime":       "audio/wav",
    "q_answers":       {},
    "q_skip_questions": False,
    "result":          None,
    "prev_page":       None,
}.items():
    if key not in st.session_state:
        st.session_state[key] = val

dark = st.session_state.dark_mode

# -- COLORS -----------------------------------------------
if dark:
    BG         = "#080c14"
    CARD_BG    = "rgba(12,16,32,0.96)"
    BORDER     = "rgba(255,255,255,0.07)"
    TEXT       = "#e8eaf6"
    TEXT2      = "#6b7199"
    EFFECT_BG  = "rgba(20,26,50,0.85)"
    TOGGLE_ICON = "☀️"
    TOGGLE_LBL  = "Light Mode"
    CARD_SHADOW = "0 8px 40px rgba(0,0,0,0.5), 0 0 0 1px rgba(110,231,247,0.1)"
else:
    BG         = "transparent"
    CARD_BG    = "rgba(255,255,255,0.75)"
    BORDER     = "rgba(92,107,192,0.14)"
    TEXT       = "#1a1d2e"
    TEXT2      = "#5c6899"
    EFFECT_BG  = "#e4e9f8"
    TOGGLE_ICON = "🌙"
    TOGGLE_LBL  = "Dark Mode"
    CARD_SHADOW = "0 4px 24px rgba(92,107,192,0.1)"

CYAN   = "#6ee7f7"
GREEN  = "#69f0ae"
RED    = "#ff5c7a"
YELLOW = "#ffd97d"
PURPLE = "#b39ddb"
BLUE   = "#5c6bc0"

# -- SLIDE DIRECTION ---------------------------------------
PAGE_ORDER = ["welcome", "questions", "voice", "analyzing", "result", "solutions"]

def get_slide_dir():
    prev  = st.session_state.prev_page
    curr  = st.session_state.page
    if prev and prev in PAGE_ORDER and curr in PAGE_ORDER:
        return "left" if PAGE_ORDER.index(curr) > PAGE_ORDER.index(prev) else "right"
    return "left"

slide_dir = get_slide_dir()

# -- GLOBAL CSS --------------------------------------------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600;700&family=Fraunces:ital,wght@0,700;1,400&display=swap');
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
@keyframes gradMove{{0%{{background-position:0% 50%}}50%{{background-position:100% 50%}}100%{{background-position:0% 50%}}}}

html,body,[data-testid="stAppViewContainer"],[data-testid="stAppViewContainer"]>.main{{
  {'animation:gradMove 20s ease infinite;background:linear-gradient(-45deg,#f3f4ff,#e8fdf5,#fff3e0,#ede9fe);background-size:400% 400%;' if not dark else 'background:#080c14;'}
  font-family:'Sora',sans-serif !important;color:{TEXT} !important;
}}
section[data-testid="stSidebar"],#MainMenu,footer,header,[data-testid="stToolbar"]{{display:none !important;}}
.block-container{{padding:0 20px 80px !important;max-width:720px !important;margin:0 auto !important;}}
iframe{{border:none !important;}}

.sd-card{{
  background:{CARD_BG};border:1px solid {BORDER};border-radius:22px;
  padding:24px 26px;margin-bottom:14px;backdrop-filter:blur(16px);
  box-shadow:{CARD_SHADOW};
}}

@keyframes slideInLeft{{from{{opacity:0;transform:translateX(60px)}}to{{opacity:1;transform:translateX(0)}}}}
@keyframes slideInRight{{from{{opacity:0;transform:translateX(-60px)}}to{{opacity:1;transform:translateX(0)}}}}
@keyframes fadeUp{{from{{opacity:0;transform:translateY(16px)}}to{{opacity:1;transform:translateY(0)}}}}
@keyframes fadeIn{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-8px)}}}}
@keyframes slideDown{{from{{opacity:0;transform:translateY(-8px)}}to{{opacity:1;transform:translateY(0)}}}}
@keyframes pulse{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.06)}}}}
@keyframes spin{{from{{transform:rotate(0deg)}}to{{transform:rotate(360deg)}}}}

.page-wrap{{animation:{'slideInLeft' if slide_dir=='left' else 'slideInRight'} 0.4s cubic-bezier(0.34,1.2,0.64,1) both;}}

.card-label{{font-size:0.65rem;text-transform:uppercase;letter-spacing:0.14em;font-weight:700;color:{TEXT2};margin-bottom:14px;}}

div.stButton>button{{
  background:{'rgba(255,255,255,0.05)' if dark else 'rgba(92,107,192,0.07)'} !important;
  border:1px solid {BORDER} !important;border-radius:999px !important;
  padding:8px 20px !important;color:{TEXT2} !important;
  font-family:'Sora',sans-serif !important;font-size:0.82rem !important;
  font-weight:500 !important;box-shadow:none !important;transition:all 0.2s !important;
}}
div.stButton>button:hover{{border-color:{CYAN} !important;color:{CYAN} !important;transform:translateY(-2px) scale(1.02) !important;box-shadow:0 6px 16px rgba(110,231,247,0.2) !important;transition:all 0.2s cubic-bezier(0.34,1.56,0.64,1) !important;}}

[data-testid="stFileUploadDropzone"]{{
  background:{EFFECT_BG} !important;border:2px dashed {BORDER} !important;
  border-radius:16px !important;padding:28px 20px !important;
}}
[data-testid="stFileUploadDropzone"]:hover{{border-color:{CYAN} !important;}}
[data-testid="stFileUploader"]{{background:transparent !important;border:none !important;}}

div[data-testid="stTabs"] [data-baseweb="tab-list"]{{
  background:{EFFECT_BG};border:1px solid {BORDER};border-radius:14px;padding:4px;gap:4px;
}}
div[data-testid="stTabs"] [data-baseweb="tab"]{{
  border-radius:10px !important;font-family:'Sora',sans-serif !important;
  font-weight:600 !important;color:{TEXT2} !important;background:transparent !important;
}}
div[data-testid="stTabs"] [aria-selected="true"]{{
  background:linear-gradient(135deg,{CYAN},#3ab8cc) !important;
  color:#080c14 !important;box-shadow:0 4px 14px rgba(110,231,247,0.3) !important;
}}
div[data-testid="stTabs"] [data-baseweb="tab-highlight"]{{display:none;}}

[data-testid="stTextInput"] input{{
  background:{EFFECT_BG} !important;border:1.5px solid {BORDER} !important;
  border-radius:12px !important;color:{TEXT} !important;
  font-family:'Sora',sans-serif !important;font-size:0.88rem !important;padding:12px 16px !important;
}}
[data-testid="stTextInput"] input:focus{{border-color:{CYAN} !important;box-shadow:0 0 0 3px rgba(110,231,247,0.12) !important;}}

.chip{{display:flex;align-items:center;gap:12px;background:{EFFECT_BG};border:1px solid {BORDER};border-radius:12px;padding:12px 16px;margin-bottom:10px;}}
.chip-name{{font-size:0.88rem;font-weight:600;color:{TEXT};}}
.chip-size{{font-size:0.74rem;color:{TEXT2};margin-top:2px;}}

[data-testid="stDownloadButton"] button{{
  background:linear-gradient(135deg,{CYAN},#3ab8cc) !important;
  border:none !important;color:#080c14 !important;font-weight:700 !important;
  border-radius:14px !important;
}}
</style>
""", unsafe_allow_html=True)

# -- BACKGROUND -------------------------------------------
if dark:
    bg_js = """
const S=Array.from({length:160},()=>({px:Math.random()*c.width,py:Math.random()*c.height,r:Math.random()*1.5+0.2,a:Math.random(),s:Math.random()*0.007+0.002,d:Math.random()>.5?1:-1,col:Math.random()>.75?'110,231,247':Math.random()>.5?'105,240,174':'255,255,255'}));
function draw(){x.clearRect(0,0,c.width,c.height);S.forEach(s=>{s.a+=s.s*s.d;if(s.a>=1||s.a<=0.05)s.d*=-1;s.a=Math.max(0.05,Math.min(1,s.a));x.beginPath();x.arc(s.px,s.py,s.r,0,Math.PI*2);x.fillStyle=`rgba(${s.col},${s.a})`;x.shadowColor=`rgba(${s.col},0.8)`;x.shadowBlur=s.r>1.2?8:3;x.fill();});requestAnimationFrame(draw);}draw();"""
else:
    bg_js = """
const B=Array.from({length:22},()=>({px:Math.random()*c.width,py:c.height+Math.random()*200,r:Math.random()*16+5,sp:Math.random()*0.45+0.15,a:Math.random()*0.1+0.04,dr:(Math.random()-.5)*.35,h:Math.random()>.5?'92,107,192':'110,231,247'}));
function draw(){x.clearRect(0,0,c.width,c.height);B.forEach(b=>{b.py-=b.sp;b.px+=b.dr;if(b.py+b.r<0){b.py=c.height+b.r;b.px=Math.random()*c.width;}const g=x.createRadialGradient(b.px,b.py,0,b.px,b.py,b.r);g.addColorStop(0,`rgba(${b.h},${b.a*1.5})`);g.addColorStop(1,`rgba(${b.h},0)`);x.beginPath();x.arc(b.px,b.py,b.r,0,Math.PI*2);x.fillStyle=g;x.fill();});requestAnimationFrame(draw);}draw();"""

components.html(f"""<!DOCTYPE html><html><head><style>*{{margin:0;padding:0}}body{{background:transparent;overflow:hidden}}canvas{{position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none}}</style></head><body>
<canvas id="c"></canvas><script>const c=document.getElementById('c'),x=c.getContext('2d');c.width=window.innerWidth||800;c.height=window.innerHeight||600;{bg_js}</script></body></html>""", height=0, scrolling=False)

# -- TOPBAR -----------------------------------------------
st.markdown('<div style="height:24px"></div>', unsafe_allow_html=True)
col_logo, col_toggle = st.columns([6, 2])
with col_logo:
    page_labels = {"welcome": "Home", "voice": "Voice", "questions": "Questions",
                   "analyzing": "Analyzing…", "result": "Result", "solutions": "Relief Kit"}
    cur_label = page_labels.get(st.session_state.page, "")
    st.markdown(
        f'<div style="font-family:\'Fraunces\',serif;font-size:1.2rem;font-weight:700;color:{TEXT}">'
        f'Stress<span style="color:{CYAN}">Sense</span>.AI '
        f'<span style="font-size:0.7rem;color:{TEXT2};font-family:\'Sora\',sans-serif;font-weight:400">/ {cur_label}</span></div>',
        unsafe_allow_html=True
    )
with col_toggle:
    if st.button(f"{TOGGLE_ICON} {TOGGLE_LBL}"):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()

st.markdown('<div style="height:12px"></div>', unsafe_allow_html=True)

# -- PAGE PROGRESS DOTS ------------------------------------
if st.session_state.page != "welcome":
    pages_show = ["voice", "questions", "analyzing", "result", "solutions"]
    dots_html  = '<div style="display:flex;justify-content:center;gap:8px;margin-bottom:20px">'
    for p in pages_show:
        curr_idx = PAGE_ORDER.index(st.session_state.page)
        p_idx    = PAGE_ORDER.index(p)
        if p_idx < curr_idx:
            color_dot, size = GREEN, "9px"
        elif p_idx == curr_idx:
            color_dot, size = CYAN, "12px"
        else:
            color_dot, size = f"{'rgba(255,255,255,0.12)' if dark else 'rgba(0,0,0,0.1)'}", "8px"
        glow = f"box-shadow:0 0 8px {CYAN};" if p_idx == curr_idx else ""
        dots_html += f'<div style="width:{size};height:{size};border-radius:50%;background:{color_dot};{glow}transition:all 0.3s"></div>'
    dots_html += '</div>'
    st.markdown(dots_html, unsafe_allow_html=True)

# -- MAIN PAGE ROUTER --------------------------------------
st.markdown('<div class="page-wrap">', unsafe_allow_html=True)

# ========================================================
# PAGE 1 — WELCOME
# ========================================================
if st.session_state.page == "welcome":
    st.markdown(f"""
    <div style="text-align:center;margin-bottom:36px;animation:fadeUp 0.7s ease both">
      <div style="font-size:56px;animation:float 3s ease-in-out infinite;display:block;margin-bottom:10px">🧘</div>
      <div style="font-family:'Fraunces',serif;font-size:clamp(2rem,5.5vw,3rem);font-weight:700;color:{TEXT};
           {'text-shadow:0 0 50px rgba(110,231,247,0.5)' if dark else ''}">
        How are you <em style="color:{CYAN}">really</em> feeling?
      </div>
      <p style="color:{TEXT2};font-size:0.92rem;margin-top:10px;font-weight:300">
        Voice-based stress detection · AI-powered insights · Real relief
      </p>
      <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:16px">
        <span style="background:{'rgba(110,231,247,0.06)' if dark else 'rgba(92,107,192,0.08)'};border:1px solid {'rgba(110,231,247,0.18)' if dark else 'rgba(92,107,192,0.14)'};border-radius:999px;padding:5px 16px;font-size:0.73rem;color:{TEXT2}">🎙️ Voice Analysis</span>
        <span style="background:{'rgba(110,231,247,0.06)' if dark else 'rgba(92,107,192,0.08)'};border:1px solid {'rgba(110,231,247,0.18)' if dark else 'rgba(92,107,192,0.14)'};border-radius:999px;padding:5px 16px;font-size:0.73rem;color:{TEXT2}">📝 5-Layer Detection</span>
        <span style="background:{'rgba(110,231,247,0.06)' if dark else 'rgba(92,107,192,0.08)'};border:1px solid {'rgba(110,231,247,0.18)' if dark else 'rgba(92,107,192,0.14)'};border-radius:999px;padding:5px 16px;font-size:0.73rem;color:{TEXT2}">💡 Real Solutions</span>
        <span style="background:{'rgba(110,231,247,0.06)' if dark else 'rgba(92,107,192,0.08)'};border:1px solid {'rgba(110,231,247,0.18)' if dark else 'rgba(92,107,192,0.14)'};border-radius:999px;padding:5px 16px;font-size:0.73rem;color:{TEXT2}">🌏 EN + Tamil</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # API Key
    st.markdown('<div class="sd-card"><div class="card-label">🔑 AI API Key</div></div>', unsafe_allow_html=True)
    api_input = st.text_input(
        "api", label_visibility="collapsed",
        type="password", placeholder="AIza... Enter your API key",
        value=st.session_state.api_key,
    )
    if api_input:
        st.session_state.api_key = api_input
    st.markdown(
        f'<p style="margin-top:6px;font-size:0.74rem;color:{TEXT2}">No key? <a href="https://aistudio.google.com/app/apikey" target="_blank" style="color:{CYAN}">Get one free →</a></p>',
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

    # Start button
    if st.button("🧘  Begin Stress Check", use_container_width=True, key="start_btn"):
        if not st.session_state.api_key:
            st.error("⚠️ Please enter your API key first.")
        else:
            st.session_state.prev_page = "welcome"
            st.session_state.page      = "questions"
            st.rerun()

# ========================================================
# PAGE 2 — VOICE RECORD
# ========================================================
elif st.session_state.page == "voice":
    prompt = random.choice(VOICE_PROMPTS)

    st.markdown(f"""
    <div style="text-align:center;margin-bottom:28px;animation:fadeUp 0.5s ease both">
      <div style="font-size:44px;animation:pulse 2s ease-in-out infinite;margin-bottom:8px">🎙️</div>
      <div style="font-family:'Fraunces',serif;font-size:1.7rem;font-weight:700;color:{TEXT}">
        Speak <em style="color:{CYAN}">freely</em>
      </div>
      <p style="color:{TEXT2};font-size:0.88rem;margin-top:8px">Your voice tells us more than words</p>
    </div>
    """, unsafe_allow_html=True)

    # Prompt card
    st.markdown(f"""
    <div style="background:{'rgba(110,231,247,0.06)' if dark else 'rgba(110,231,247,0.1)'};
         border:1.5px solid rgba(110,231,247,0.25);border-radius:16px;
         padding:18px 20px;margin-bottom:16px;text-align:center;animation:fadeUp 0.6s ease both">
      <div style="font-size:0.65rem;text-transform:uppercase;letter-spacing:0.12em;font-weight:700;
           color:{CYAN};margin-bottom:8px">💬 Talk about this</div>
      <div style="font-size:0.92rem;color:{TEXT};line-height:1.6;font-style:italic">"{prompt}"</div>
      <div style="font-size:0.68rem;color:{TEXT2};margin-top:8px">Speak for at least 15 seconds · Any language</div>
    </div>
    """, unsafe_allow_html=True)

    # Audio input tabs
    st.markdown('<div class="sd-card"><div class="card-label">🎙️ Record or Upload Your Voice</div></div>', unsafe_allow_html=True)

    tab_rec, tab_upload = st.tabs(["🎙️  Live Record", "📁  Upload File"])
    voice_bytes = None

    with tab_rec:
        try:
            from audio_recorder_streamlit import audio_recorder
            st.markdown(f"""
            <div style="text-align:center;padding:12px 0 6px">
              <div style="font-size:0.82rem;color:{TEXT2}">Press record · Speak for 15+ seconds · Press stop</div>
            </div>
            """, unsafe_allow_html=True)
            recorded = audio_recorder(
                text="", recording_color=CYAN, neutral_color="#6b7199",
                icon_name="microphone", icon_size="3x",
                pause_threshold=3.0, sample_rate=22050,
            )
            if recorded:
                st.session_state.recorded_bytes = recorded
            if st.session_state.recorded_bytes:
                voice_bytes = st.session_state.recorded_bytes
                st.audio(st.session_state.recorded_bytes, format="audio/wav")
                mb = len(st.session_state.recorded_bytes) / 1024 / 1024
                st.markdown(f"""
                <div class="chip" style="margin-top:8px">
                  <span style="font-size:1.4rem">🔴</span>
                  <div>
                    <div class="chip-name">Live Recording</div>
                    <div class="chip-size">{mb:.2f} MB · Ready</div>
                  </div>
                </div>
                """, unsafe_allow_html=True)
        except ImportError:
            st.warning("pip install audio-recorder-streamlit")

    with tab_upload:
        uploaded = st.file_uploader("Upload", label_visibility="collapsed", type=["wav","mp3","ogg","m4a","webm"])
        if uploaded:
            st.session_state.file_bytes = uploaded.read()
            st.session_state.file_name  = uploaded.name
            st.session_state.file_mime  = uploaded.type or "audio/wav"
        if st.session_state.file_bytes:
            voice_bytes = st.session_state.file_bytes
            st.audio(st.session_state.file_bytes)
            mb = len(st.session_state.file_bytes) / 1024 / 1024
            st.markdown(f"""
            <div class="chip">
              <span style="font-size:1.4rem">🎵</span>
              <div>
                <div class="chip-name">{st.session_state.file_name}</div>
                <div class="chip-size">{mb:.2f} MB</div>
              </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Store voice
    if voice_bytes:
        st.session_state.voice_bytes = voice_bytes
        st.session_state.voice_mime  = st.session_state.file_mime if st.session_state.file_bytes and voice_bytes is st.session_state.file_bytes else "audio/wav"

    # Navigation
    st.markdown('<div class="sd-card" style="padding:18px 26px">', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back", key="voice_back", use_container_width=True):
            st.session_state.prev_page = "voice"
            st.session_state.page      = "questions"
            st.rerun()
    with col2:
        if st.button("Next: Questions →", key="voice_next", use_container_width=True):
            if not st.session_state.voice_bytes:
                st.error("⚠️ Please record or upload your voice first.")
            else:
                st.session_state.prev_page = "voice"
                st.session_state.page      = "analyzing"
                st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# ========================================================
# PAGE 3 — QUESTIONS
# ========================================================
elif st.session_state.page == "questions":
    from question_page import render_question_page, init_question_state
    init_question_state()

    st.markdown(f"""
    <div style="text-align:center;margin-bottom:20px;animation:fadeUp 0.5s ease both">
      <div style="font-family:'Fraunces',serif;font-size:1.5rem;font-weight:700;color:{TEXT}">
        A few <em style="color:{CYAN}">quick</em> questions
      </div>
      <p style="color:{TEXT2};font-size:0.82rem;margin-top:6px">Answer what you can · Skip anything · More = better accuracy</p>
    </div>
    """, unsafe_allow_html=True)

    # Skip all option
    if not st.session_state.q_skip_questions:
        st.markdown(f"""
        <div style="display:flex;align-items:center;justify-content:space-between;
             padding:10px 16px;background:{EFFECT_BG};border:1px solid {BORDER};
             border-radius:12px;margin-bottom:12px">
          <div style="font-size:0.78rem;color:{TEXT2}">Want to skip all questions and analyze voice only?</div>
        </div>
        """, unsafe_allow_html=True)
        col_skip, col_space = st.columns([1, 2])
        with col_skip:
            if st.button("Skip All →", key="skip_all_q"):
                st.session_state.q_skip_questions = True
                st.session_state.prev_page        = "questions"
                st.session_state.page             = "voice"
                st.rerun()

    st.markdown('<div class="sd-card">', unsafe_allow_html=True)
    result = render_question_page(
        dark, TEXT, TEXT2, CYAN, GREEN, RED, YELLOW, PURPLE,
        CARD_BG, BORDER, EFFECT_BG, BG
    )
    st.markdown('</div>', unsafe_allow_html=True)

    if result == "done" or st.session_state.q_done:
        st.session_state.prev_page = "questions"
        st.session_state.page      = "voice"
        st.rerun()

    # Back button
    if st.button("← Back to Welcome", key="q_back"):
        st.session_state.prev_page = "questions"
        st.session_state.page      = "welcome"
        st.rerun()

# ========================================================
# PAGE 4 — ANALYZING
# ========================================================
elif st.session_state.page == "analyzing":
    # Run analysis
    if st.session_state.result is None:
        with st.spinner("Analyzing your voice..."):
            try:
                from analyzer import analyze
                answers = st.session_state.q_answers if not st.session_state.q_skip_questions else {}
                result  = analyze(
                    api_key     = st.session_state.api_key,
                    audio_bytes = st.session_state.voice_bytes,
                    filename    = st.session_state.file_name or "recording.wav",
                    mime_type   = st.session_state.voice_mime,
                    answers     = answers,
                )
                st.session_state.result    = result
                st.session_state.prev_page = "analyzing"
                st.session_state.page      = "result"
                st.rerun()
            except Exception as e:
                st.error(f"Analysis failed: {e}")
                if st.button("← Try Again"):
                    st.session_state.page   = "voice"
                    st.session_state.result = None
                    st.rerun()
    else:
        st.session_state.prev_page = "analyzing"
        st.session_state.page      = "result"
        st.rerun()

# ========================================================
# PAGE 5 — RESULT
# ========================================================
elif st.session_state.page == "result":
    if not st.session_state.result:
        st.session_state.page = "analyzing"
        st.rerun()

    st.markdown(f"""
    <div style="text-align:center;margin-bottom:20px;animation:fadeUp 0.5s ease both">
      <div style="font-family:'Fraunces',serif;font-size:1.5rem;font-weight:700;color:{TEXT}">
        Your <em style="color:{CYAN}">results</em>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sd-card">', unsafe_allow_html=True)
    from result_page import render_result_page
    action = render_result_page(
        st.session_state.result,
        dark, TEXT, TEXT2, CYAN, GREEN, RED, YELLOW, PURPLE,
        CARD_BG, BORDER, EFFECT_BG, BG
    )
    st.markdown('</div>', unsafe_allow_html=True)

    if action == "solutions":
        st.session_state.prev_page = "result"
        st.session_state.page      = "solutions"
        st.rerun()

# ========================================================
# PAGE 6 — SOLUTIONS
# ========================================================
elif st.session_state.page == "solutions":
    if not st.session_state.result:
        st.session_state.page = "result"
        st.rerun()

    st.markdown(f"""
    <div style="text-align:center;margin-bottom:20px;animation:fadeUp 0.5s ease both">
      <div style="font-family:'Fraunces',serif;font-size:1.5rem;font-weight:700;color:{TEXT}">
        Your <em style="color:{CYAN}">relief kit</em>
      </div>
    </div>
    """, unsafe_allow_html=True)

    from solutions import render_solutions_page
    action = render_solutions_page(
        st.session_state.result,
        st.session_state.api_key,
        dark, TEXT, TEXT2, CYAN, GREEN, RED, YELLOW, PURPLE,
        CARD_BG, BORDER, EFFECT_BG, BG
    )

    if action == "restart":
        # Reset everything
        for key in ["voice_bytes", "recorded_bytes", "file_bytes", "file_name",
                    "q_answers", "q_skip_questions", "result", "q_done",
                    "q_current_idx", "q_batch_idx", "q_open_categories",
                    "sol_open", "sol_comedy", "sol_song", "sol_song_gen"]:
            if key in st.session_state:
                del st.session_state[key]
        st.session_state.prev_page = "solutions"
        st.session_state.page      = "welcome"
        st.rerun()

    # Back to results
    if st.button("← Back to Results", key="sol_back"):
        st.session_state.prev_page = "solutions"
        st.session_state.page      = "result"
        st.rerun()

st.markdown('</div>', unsafe_allow_html=True)  # close page-wrap