# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import streamlit as _si
if _si.session_state.get("_pg")!="vc": _si.session_state["result_audio"]=None;_si.session_state["_pg"]="vc"

import streamlit.components.v1 as _cbg
_cbg.html('<html><head><style>*{margin:0;padding:0}body{width:0;height:0;overflow:hidden}</style></head><body><script>(function(){var doc=window.parent.document,par=window.parent;var og=doc.getElementById("__vo_gw");if(og){og.style.left="-999px";og.style.top="-999px";}if(doc.__m_cleanup)doc.__m_cleanup();var cv=doc.getElementById("__sp_cv");if(!cv){cv=doc.createElement("canvas");cv.id="__sp_cv";cv.style.cssText="position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:999";doc.body.appendChild(cv);}cv.width=par.innerWidth||1400;cv.height=par.innerHeight||900;var ctx=cv.getContext("2d");var COLS=["#a78bfa","#c4b5fd","#6ee7f7","#e9d5ff","#ffffff"];var sparks=[],rings=[];var running=true,lx=-1,ly=-1;function onMove(e){var dx=e.clientX-lx,dy=e.clientY-ly,spd=Math.sqrt(dx*dx+dy*dy);lx=e.clientX;ly=e.clientY;var n=Math.min(9,Math.floor(spd/4)+2);for(var i=0;i<n;i++){var t=Math.min(1,spd/80);sparks.push({x:e.clientX+(Math.random()-0.5)*6,y:e.clientY+(Math.random()-0.5)*6,vx:(Math.random()-0.5)*5+dx*0.08,vy:(Math.random()-0.5)*5+dy*0.08-1.5,r:Math.random()*2.5+0.6,a:0.85+t*0.15,glow:8+t*12,c:COLS[Math.floor(Math.random()*COLS.length)]});}if(Math.random()>0.65){rings.push({x:e.clientX,y:e.clientY,r:3,a:0.65,c:COLS[Math.floor(Math.random()*3)]});}}doc.addEventListener("mousemove",onMove);function loop(){if(!running)return;ctx.clearRect(0,0,cv.width,cv.height);for(var i=rings.length-1;i>=0;i--){var rg=rings[i];rg.r+=2.5;rg.a-=0.04;if(rg.a<=0){rings.splice(i,1);continue;}ctx.beginPath();ctx.arc(rg.x,rg.y,rg.r,0,Math.PI*2);ctx.strokeStyle=rg.c;ctx.globalAlpha=rg.a;ctx.lineWidth=1.5;ctx.shadowColor=rg.c;ctx.shadowBlur=8;ctx.stroke();ctx.globalAlpha=1;}for(var i=sparks.length-1;i>=0;i--){var s=sparks[i];s.x+=s.vx;s.y+=s.vy;s.vy+=0.12;s.vx*=0.98;s.a-=0.022;s.r*=0.97;if(s.a<=0){sparks.splice(i,1);continue;}ctx.beginPath();ctx.arc(s.x,s.y,s.r,0,Math.PI*2);ctx.fillStyle=s.c;ctx.globalAlpha=s.a;ctx.shadowColor=s.c;ctx.shadowBlur=s.glow;ctx.fill();ctx.globalAlpha=1;}requestAnimationFrame(loop);}loop();doc.__m_cleanup=function(){running=false;doc.removeEventListener("mousemove",onMove);var el=doc.getElementById("__sp_cv");if(el)el.remove();};window.addEventListener("unload",function(){if(doc.__m_cleanup)doc.__m_cleanup();});})();</script></body></html>', height=1, scrolling=False)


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
import numpy as np
import io
from effects import (
    load_audio, to_wav_bytes, apply_effect,
    EFFECTS, EFFECT_EMOJIS, EFFECT_DESC, EFFECT_CATEGORIES
)

# -- PAGE CONFIG -------------------------------------------
st.set_page_config(
    page_title="VoiceShift.AI",
    page_icon="🎙️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# -- SESSION STATE -----------------------------------------
for key, val in {
    "dark_mode":        False,
    "file_bytes":       None,
    "file_name":        "",
    "file_size":        "",
    "file_mime":        "audio/wav",
    "recorded_bytes":   None,
    "result_audio":     None,
    "selected_effect":  "Robot",
    "orig_audio":       None,
    "active_category":  "⭐ Popular",
    "open_categories":  {"⭐ Popular"},
}.items():
    if key not in st.session_state:
        st.session_state[key] = val

dark = st.session_state.dark_mode

# -- COLORS -----------------------------------------------
if dark:
    BG          = "#080b14"
    CARD_BG     = "rgba(14,18,36,0.95)"
    BORDER      = "rgba(255,255,255,0.07)"
    TEXT        = "#e8eaf6"
    TEXT2       = "#6b7199"
    INP_BG      = "rgba(22,28,52,0.9)"
    STEP_BG     = "rgba(22,28,52,0.6)"
    TOGGLE_ICON = "☀️"
    TOGGLE_LBL  = "Light Mode"
    CARD_SHADOW = "0 8px 40px rgba(0,0,0,0.5), 0 0 0 1px rgba(110,231,247,0.12)"
    EFFECT_BG   = "rgba(22,28,52,0.8)"
    EFFECT_HOV  = "rgba(110,231,247,0.1)"
else:
    BG          = "transparent"
    CARD_BG     = "rgba(255,255,255,0.75)"
    BORDER      = "rgba(92,107,192,0.15)"
    TEXT        = "#1a1d2e"
    TEXT2       = "#5c6899"
    INP_BG      = "#e2e7f8"
    STEP_BG     = "#e2e7f8"
    TOGGLE_ICON = "🌙"
    TOGGLE_LBL  = "Dark Mode"
    CARD_SHADOW = "0 4px 24px rgba(92,107,192,0.12), 0 0 0 1px rgba(92,107,192,0.10)"
    EFFECT_BG   = "#e8edf8"
    EFFECT_HOV  = "rgba(110,231,247,0.15)"

CYAN   = "#6ee7f7"
PINK   = "#ff6b9d"
PURPLE = "#b39ddb"
YELLOW = "#ffd97d"
GREEN  = "#69f0ae"
BLUE   = "#5c6bc0"
ORANGE = "#ffab40"

# -- MAIN CSS ---------------------------------------------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600;700&family=Fraunces:ital,wght@0,700;1,400&display=swap');
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
@keyframes gradMove{{0%{{background-position:0% 50%}}50%{{background-position:100% 50%}}100%{{background-position:0% 50%}}}}
@keyframes popUp{{0%{{transform:scale(0.5);opacity:0}}70%{{transform:scale(1.1);opacity:1}}100%{{transform:scale(1);opacity:1}}}}


html,body,[data-testid="stAppViewContainer"],[data-testid="stAppViewContainer"]>.main{{
  {'animation:gradMove 8s ease infinite;background:linear-gradient(-45deg,#f0b8a8,#e8c4b8,#d4a090,#f5c5b5) !important;background-size:400% 400% !important;' if not dark else 'background:#080b14;'}
  font-family:'Sora',sans-serif !important;color:{TEXT} !important;
}}
section[data-testid="stSidebar"],#MainMenu,footer,header,[data-testid="stToolbar"]{{display:none !important;}}
.block-container{{padding:0 20px 80px !important;max-width:740px !important;margin:0 auto !important;}}
iframe{{border:none !important;}}

.vc-card{{
  background:{CARD_BG};border:1px solid {BORDER};border-radius:22px;
  padding:24px 26px;margin-bottom:14px;backdrop-filter:blur(16px);
  box-shadow:{CARD_SHADOW};animation:fadeUp 0.5s ease both;
}}
@keyframes fadeUp{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:translateY(0)}}}}

.card-label{{font-size:0.65rem;text-transform:uppercase;letter-spacing:0.14em;font-weight:700;color:{TEXT2};margin-bottom:16px;}}

.hero-wrap{{text-align:center;margin-bottom:40px;animation:fadeUp 0.7s ease both}}
.hero-emoji{{font-size:56px;display:block;animation:float 3s ease-in-out infinite;margin-bottom:10px;}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-8px)}}}}
.hero-title{{
  font-family:'Fraunces',serif;font-size:clamp(2.2rem,5.5vw,3rem);font-weight:700;
  line-height:1.1;color:{TEXT};
  {'text-shadow:0 0 50px rgba(110,231,247,0.6),0 0 100px rgba(110,231,247,0.2)' if dark else 'text-shadow:0 2px 20px rgba(92,107,192,0.2)'};
}}
.hero-title em{{font-style:italic;color:{CYAN};}}
.hero-sub{{color:{TEXT2};font-size:0.92rem;margin-top:10px;font-weight:300;letter-spacing:0.02em;}}
.pills{{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:16px;}}
.pill{{
  background:{'rgba(110,231,247,0.06)' if dark else 'rgba(92,107,192,0.08)'};
  border:1px solid {'rgba(110,231,247,0.2)' if dark else 'rgba(92,107,192,0.15)'};
  border-radius:999px;padding:5px 16px;font-size:0.73rem;color:{TEXT2};
}}

div.stButton>button{{
  background:{'rgba(255,255,255,0.05)' if dark else 'rgba(92,107,192,0.07)'} !important;
  border:1px solid {BORDER} !important;border-radius:999px !important;
  padding:7px 20px !important;color:{TEXT2} !important;
  font-family:'Sora',sans-serif !important;font-size:0.82rem !important;
  font-weight:500 !important;width:auto !important;
  box-shadow:none !important;transition:all 0.2s !important;
}}
div.stButton>button:hover{{border-color:{CYAN} !important;color:{CYAN} !important;background:{'rgba(110,231,247,0.08)' if dark else 'rgba(110,231,247,0.1)'} !important;transform:translateY(-2px) scale(1.02) !important;box-shadow:0 6px 16px rgba(167,139,250,0.25) !important;transition:all 0.2s cubic-bezier(0.34,1.56,0.64,1) !important;}}

[data-testid="stFileUploadDropzone"]{{
  background:{EFFECT_BG} !important;border:2px dashed {BORDER} !important;
  border-radius:16px !important;padding:32px 20px !important;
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
  color:#080b14 !important;box-shadow:0 4px 14px rgba(110,231,247,0.35) !important;
}}
div[data-testid="stTabs"] [data-baseweb="tab-highlight"]{{display:none;}}

.cat-tabs{{display:flex;gap:8px;margin-bottom:16px;flex-wrap:wrap;}}
.cat-tab{{
  padding:6px 16px;border-radius:999px;font-size:0.75rem;font-weight:600;
  border:1.5px solid {BORDER};cursor:pointer;transition:all 0.2s;color:{TEXT2};
  background:{EFFECT_BG};
}}
.cat-tab.active{{
  background:linear-gradient(135deg,{CYAN},#3ab8cc);color:#080b14;
  border-color:transparent;box-shadow:0 4px 14px rgba(110,231,247,0.3);
}}

/* Hide accordion toggle buttons — header div handles visual */
div[data-testid="stButton"] button[kind="secondary"]:has(+ *) {{display:none}}
button[key*="toggle_"] {{
  position:absolute !important;opacity:0 !important;width:100% !important;
  height:48px !important;top:0 !important;left:0 !important;cursor:pointer !important;
  z-index:10 !important;
}}

.effect-grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;}}
.effect-card{{
  background:{EFFECT_BG};border:1.5px solid {BORDER};border-radius:16px;
  padding:14px 10px;text-align:center;cursor:pointer;transition:all 0.22s;position:relative;
}}
.effect-card:hover{{
  border-color:{CYAN};background:{EFFECT_HOV};
  transform:translateY(-3px);box-shadow:0 6px 20px rgba(110,231,247,0.18);
}}

.effect-card.active{{
  border-color:{CYAN};background:{EFFECT_HOV};
  box-shadow:0 0 0 2px {CYAN}, 0 6px 24px rgba(110,231,247,0.25);
}}
.effect-card.active::after{{
  content:'✓';position:absolute;top:6px;right:8px;
  font-size:0.65rem;font-weight:800;color:{CYAN};
}}
.eff-emoji{{font-size:1.8rem;display:block;margin-bottom:6px;}}
.eff-name{{font-size:0.72rem;font-weight:700;color:{TEXT};line-height:1.3;}}
.eff-desc{{font-size:0.6rem;color:{TEXT2};margin-top:3px;line-height:1.4;}}

.chip{{display:flex;align-items:center;gap:12px;background:{EFFECT_BG};border:1px solid {BORDER};border-radius:12px;padding:12px 16px;margin-bottom:10px;}}
.chip-name{{font-size:0.88rem;font-weight:600;color:{TEXT};}}
.chip-size{{font-size:0.74rem;color:{TEXT2};margin-top:2px;}}

.result-label{{font-size:0.78rem;font-weight:600;margin:12px 0 6px;}}
.disclaimer{{text-align:center;font-size:0.7rem;color:{TEXT2};margin-top:20px;line-height:1.8;opacity:0.65;}}

/* Effect chip buttons */
div[data-testid="stButton"].vc-chip>button{{
  border-radius:10px !important;padding:14px 10px !important;
  min-width:88px !important;height:auto !important;
  display:flex !important;flex-direction:column !important;
  align-items:center !important;justify-content:center !important;
  white-space:normal !important;line-height:1.3 !important;
  font-size:0.66rem !important;font-weight:700 !important;
  background:{EFFECT_BG} !important;border:1.5px solid {BORDER} !important;
  color:{TEXT} !important;transition:all 0.25s !important;
}}
div[data-testid="stButton"].vc-chip>button:hover{{
  border-color:#a78bfa !important;color:#a78bfa !important;
  box-shadow:0 0 18px rgba(167,139,250,0.45),0 0 6px rgba(167,139,250,0.3) !important;
  transform:translateY(-2px) !important;
  background:rgba(167,139,250,0.08) !important;
}}
div[data-testid="stButton"].vc-chip-active>button{{
  border-radius:10px !important;
  border:2px solid #a78bfa !important;
  background:rgba(167,139,250,0.18) !important;
  color:#a78bfa !important;
  box-shadow:0 0 20px rgba(167,139,250,0.5),0 0 40px rgba(167,139,250,0.2) !important;
}}

[data-testid="stSlider"] label{{color:{TEXT2} !important;font-size:0.8rem !important;}}
[data-testid="stDownloadButton"] button{{
  background:linear-gradient(135deg,{CYAN},#3ab8cc) !important;
  border:none !important;color:#080b14 !important;font-weight:700 !important;
  border-radius:14px !important;padding:10px 20px !important;
}}
</style>
""", unsafe_allow_html=True)


# Light mode leaf shadow overlay
if not dark:
    st.markdown("""
    <style>
    body::before {
      content: '';
      position: fixed;
      inset: 0;
      pointer-events: none;
      z-index: 0;
      opacity: 0.13;
      background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 800 600'%3E%3Cg fill='none' stroke='%23704030' stroke-width='2.5' stroke-linecap='round'%3E%3Cpath d='M680,50 Q600,150 500,300'/%3E%3Cpath d='M680,50 Q560,120 480,280'/%3E%3Cpath d='M680,50 Q620,170 550,320'/%3E%3Cpath d='M680,50 Q580,100 460,240'/%3E%3Cpath d='M680,50 Q640,190 580,340'/%3E%3Cpath d='M680,50 Q540,130 440,260'/%3E%3Cpath d='M680,50 Q660,210 620,360'/%3E%3Cpath d='M50,10 Q120,120 200,280'/%3E%3Cpath d='M50,10 Q80,140 140,300'/%3E%3Cpath d='M50,10 Q100,100 180,260'/%3E%3Cpath d='M50,10 Q60,160 100,320'/%3E%3C/g%3E%3C/svg%3E");
      background-size: cover;
      background-position: center;
    }
    </style>
    """, unsafe_allow_html=True)

# -- BACKGROUND -------------------------------------------
if dark:
    bg_html = """<!DOCTYPE html><html><head><style>*{margin:0;padding:0}body{background:transparent;overflow:hidden}canvas{position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none}</style></head><body>
<canvas id="c"></canvas><script>
const c=document.getElementById('c'),x=c.getContext('2d');
c.width=window.innerWidth||800;c.height=window.innerHeight||600;
const S=Array.from({length:180},()=>({px:Math.random()*c.width,py:Math.random()*c.height,r:Math.random()*1.6+0.2,a:Math.random(),s:Math.random()*0.007+0.002,d:Math.random()>.5?1:-1,col:Math.random()>.75?'110,231,247':Math.random()>.5?'179,157,219':'255,255,255'}));
function draw(){x.clearRect(0,0,c.width,c.height);S.forEach(s=>{s.a+=s.s*s.d;if(s.a>=1||s.a<=0.05)s.d*=-1;s.a=Math.max(0.05,Math.min(1,s.a));x.beginPath();x.arc(s.px,s.py,s.r,0,Math.PI*2);x.fillStyle=`rgba(${s.col},${s.a})`;x.shadowColor=`rgba(${s.col},0.8)`;x.shadowBlur=s.r>1.2?10:3;x.fill();});requestAnimationFrame(draw);}draw();
</script></body></html>"""
else:
    bg_html = """<!DOCTYPE html><html><head><style>*{margin:0;padding:0}body{background:transparent;overflow:hidden}canvas{position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none}</style></head><body>
<canvas id="c"></canvas><script>
const c=document.getElementById('c'),x=c.getContext('2d');
c.width=window.innerWidth||800;c.height=window.innerHeight||600;
const B=Array.from({length:25},()=>({px:Math.random()*c.width,py:c.height+Math.random()*200,r:Math.random()*18+6,sp:Math.random()*0.5+0.15,a:Math.random()*0.12+0.04,dr:(Math.random()-.5)*.4,h:Math.random()>.5?'92,107,192':'110,231,247'}));
function draw(){x.clearRect(0,0,c.width,c.height);B.forEach(b=>{b.py-=b.sp;b.px+=b.dr;if(b.py+b.r<0){b.py=c.height+b.r;b.px=Math.random()*c.width;}const g=x.createRadialGradient(b.px,b.py,0,b.px,b.py,b.r);g.addColorStop(0,`rgba(${b.h},${b.a*1.6})`);g.addColorStop(1,`rgba(${b.h},0)`);x.beginPath();x.arc(b.px,b.py,b.r,0,Math.PI*2);x.fillStyle=g;x.fill();});requestAnimationFrame(draw);}draw();
</script></body></html>"""
components.html(bg_html, height=0, scrolling=False)

# -- TOPBAR -----------------------------------------------
st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)
col_logo, col_toggle = st.columns([6, 2])
with col_logo:
    st.markdown(
        f'<div style="font-family:\'Fraunces\',serif;font-size:1.25rem;font-weight:700;color:{TEXT}">'
        f'Voice<span style="color:{CYAN}">Shift</span><span style="color:{TEXT2}">.AI</span> 🎙️</div>',
        unsafe_allow_html=True
    )
with col_toggle:
    if st.button(f"{TOGGLE_ICON} {TOGGLE_LBL}"):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()

st.markdown('<div style="height:16px"></div>', unsafe_allow_html=True)

# -- HERO -------------------------------------------------
st.markdown(f"""
<div class="hero-wrap">
  <span class="hero-emoji">🎙️</span>
  <div class="hero-title">Voice <em>Shifter</em></div>
  <p class="hero-sub">Transform your voice with 24 effects · Upload or Record live</p>
  <div class="pills">
    <span class="pill">🎵 Upload Audio</span>
    <span class="pill">🎙️ Live Record</span>
    <span class="pill">🎭 24 Effects</span>
    <span class="pill">🎛️ Fine Tune</span>
    <span class="pill">💾 Download</span>
  </div>
</div>
""", unsafe_allow_html=True)

# -- AUDIO INPUT -------------------------------------------
st.markdown('<div class="vc-card"><div class="card-label">🎙️ Step 1 — Audio Input</div></div>', unsafe_allow_html=True)

tab_upload, tab_record = st.tabs(["📁  Upload File", "🎙️  Live Record"])
audio_bytes = None

with tab_upload:
    uploaded = st.file_uploader(
        "Upload", label_visibility="collapsed",
        type=["wav", "mp3", "ogg", "m4a", "webm"],
    )
    if uploaded:
        st.session_state.file_bytes   = uploaded.read()
        st.session_state.file_name    = uploaded.name
        st.session_state.file_mime    = uploaded.type or "audio/wav"
        mb = len(st.session_state.file_bytes) / 1024 / 1024
        st.session_state.file_size    = f"{mb:.2f} MB"
        st.session_state.result_audio = None

    if st.session_state.file_bytes:
        st.markdown(f"""
        <div class="chip">
          <span style="font-size:1.5rem">🎵</span>
          <div>
            <div class="chip-name">{st.session_state.file_name}</div>
            <div class="chip-size">{st.session_state.file_size}</div>
          </div>
        </div>
        """, unsafe_allow_html=True)
        st.audio(st.session_state.file_bytes)
        if st.button("✕ Remove", key="rm_file"):
            st.session_state.file_bytes   = None
            st.session_state.result_audio = None
            st.rerun()
        audio_bytes = st.session_state.file_bytes

with tab_record:
    try:
        from audio_recorder_streamlit import audio_recorder
        st.markdown(f"""
        <div style="text-align:center;padding:16px 0 8px">
          <div style="font-size:0.85rem;color:{TEXT2};margin-bottom:4px">
            🎙️ Press record · Speak · Press stop
          </div>
          <div style="font-size:0.72rem;color:{TEXT2};opacity:0.6">
            Keep mic close for best quality
          </div>
        </div>
        """, unsafe_allow_html=True)
        recorded = audio_recorder(
            text="", recording_color=CYAN, neutral_color="#6b7199",
            icon_name="microphone", icon_size="3x",
            pause_threshold=3.0, sample_rate=22050,
        )
        if recorded:
            st.session_state.recorded_bytes = recorded
            st.session_state.result_audio   = None
        if st.session_state.recorded_bytes:
            audio_bytes = st.session_state.recorded_bytes
            st.audio(st.session_state.recorded_bytes, format="audio/wav")
            mb = len(st.session_state.recorded_bytes) / 1024 / 1024
            st.markdown(f"""
            <div class="chip" style="margin-top:8px">
              <span style="font-size:1.5rem">🔴</span>
              <div>
                <div class="chip-name">Live Recording</div>
                <div class="chip-size">{mb:.2f} MB · Ready to transform</div>
              </div>
            </div>
            """, unsafe_allow_html=True)
    except ImportError:
        st.warning("pip install audio-recorder-streamlit")

st.markdown('</div>', unsafe_allow_html=True)

# -- EFFECT SELECTOR ---------------------------------------
st.markdown('<div class="vc-card"><div class="card-label">🎭 Step 2 — Choose Effect</div></div>', unsafe_allow_html=True)

# ── Surprise Me button
import random as _random
col_s1, col_s2, col_s3 = st.columns([2, 1.2, 2])
with col_s2:
    if st.button("🎲 Surprise!", key="surprise_btn"):
        st.session_state.selected_effect = _random.choice(list(EFFECTS.keys()))
        st.session_state.result_audio = None
        st.rerun()

# ── Selected effect info bar
sel = st.session_state.selected_effect
st.markdown(f"""
<div style="margin-bottom:14px;padding:10px 16px;border-radius:12px;
     background:{'rgba(167,139,250,0.1)' if dark else 'rgba(167,139,250,0.12)'};
     border:1.5px solid rgba(167,139,250,0.35);display:flex;align-items:center;gap:10px;">
  <span style="font-size:1.5rem">{EFFECT_EMOJIS.get(sel,'🎙️')}</span>
  <div>
    <div style="font-size:0.78rem;font-weight:700;color:#a78bfa">Selected: {sel}</div>
    <div style="font-size:0.65rem;color:{TEXT2}">{EFFECT_DESC.get(sel,'')}</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Category tabs — instant switch, no rerun
ALL_CATS = {"🌟 All": list(EFFECTS.keys())}
ALL_CATS.update(EFFECT_CATEGORIES)
cat_keys = list(ALL_CATS.keys())

tabs = st.tabs(cat_keys)

for tab_obj, ck in zip(tabs, cat_keys):
    with tab_obj:
        cur_effects = ALL_CATS[ck]
        chip_cols = st.columns(min(len(cur_effects), 4))
        for di, name in enumerate(cur_effects):
            is_sel = st.session_state.selected_effect == name
            css_cls = "vc-chip-active" if is_sel else "vc-chip"
            emoji  = EFFECT_EMOJIS.get(name, "🎙️")
            desc   = EFFECT_DESC.get(name, "")
            nl = "\n"
            label  = emoji + nl + name + nl + desc
            with chip_cols[di % min(len(cur_effects), 4)]:
                st.markdown(f'<div class="{css_cls}">', unsafe_allow_html=True)
                if st.button(label, key=f"chip_{ck}_{name}"):
                    st.session_state.selected_effect = name
                    st.session_state.result_audio    = None
                    st.rerun()
                st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# -- FINE TUNE ---------------------------------------------
st.markdown('<div class="vc-card"><div class="card-label">🎛️ Step 3 — Fine Tune</div></div>', unsafe_allow_html=True)
age_map = {
    "👶 Baby": 9, "🧒 Child": 5, "🧑 Adult": 0, "👴 Elderly": -3, "🧓 Old": -6
}
age_sel = st.select_slider(
    "🎂 Voice Age",
    options=list(age_map.keys()),
    value="🧑 Adult"
)
age_pitch = age_map[age_sel]

col1, col2 = st.columns(2)
with col1:
    pitch_adj = st.slider("Pitch Fine-Tune (semitones)", -6.0, 6.0, 0.0, step=0.5)
with col2:
    speed_adj = st.slider("Speed Adjust", 0.5, 2.0, 1.0, step=0.05)

# Combine age pitch + manual pitch
pitch_adj = pitch_adj + age_pitch
st.markdown('</div>', unsafe_allow_html=True)

# -- TRANSFORM BUTTON --------------------------------------
transform = st.button("✨  Transform Voice", use_container_width=True, key="transform_btn")


if transform:
    if not audio_bytes:
        st.error("Please upload or record audio first.")
    else:
        with st.spinner(f"Applying {st.session_state.selected_effect}…"):
            try:
                fname = st.session_state.file_name or "recording.wav"
                y, sr = load_audio(audio_bytes, fname)
                st.session_state.orig_audio = to_wav_bytes(y, sr)
                out = apply_effect(
                    y, sr,
                    effect_name  = st.session_state.selected_effect,
                    pitch_adjust = pitch_adj,
                    speed_adjust = speed_adj,
                )
                st.session_state.result_audio = to_wav_bytes(out, sr)
            except Exception as e:
                st.error(f"Error: {e}")

# -- RESULT -----------------------------------------------
if st.session_state.result_audio:
    effect = st.session_state.selected_effect
    emoji  = EFFECT_EMOJIS.get(effect, "🎙️")

    
    st.markdown(f'<div class="vc-card"><div class="card-label">✅ Result — {emoji} {effect}</div></div>', unsafe_allow_html=True)

    # Waveform overlay
    try:
        import librosa as _lb
        y_o, _ = _lb.load(io.BytesIO(st.session_state.orig_audio),   sr=None, mono=True)
        y_r, _ = _lb.load(io.BytesIO(st.session_state.result_audio), sr=None, mono=True)
        step1  = max(1, len(y_o) // 300)
        step2  = max(1, len(y_r) // 300)
        o_vals = y_o[::step1][:300].tolist()
        r_vals = y_r[::step2][:300].tolist()

        wv_html = f"""<!DOCTYPE html><html><head>
<style>*{{margin:0;padding:0;box-sizing:border-box}}body{{background:transparent;font-family:'Sora',sans-serif;padding:4px 0}}</style>
</head><body>
<canvas id="wv" width="680" height="110" style="width:100%;border-radius:12px;background:{'rgba(22,28,52,0.6)' if dark else '#e2e7f8'}"></canvas>
<div style="display:flex;gap:18px;margin-top:7px;font-size:0.68rem;opacity:0.85">
  <span style="color:{BLUE}">● Original</span>
  <span style="color:{CYAN}">● Transformed</span>
</div>
<script>
const o={o_vals},r={r_vals};
const cv=document.getElementById('wv'),ctx=cv.getContext('2d');
const W=cv.width,H=cv.height,mid=H/2;
ctx.strokeStyle='rgba(255,255,255,0.04)';ctx.lineWidth=1;
ctx.beginPath();ctx.moveTo(0,mid);ctx.lineTo(W,mid);ctx.stroke();
function wave(data,color,alpha,lw){{
  ctx.beginPath();ctx.strokeStyle=color;ctx.globalAlpha=alpha;ctx.lineWidth=lw;
  data.forEach((v,i)=>{{const x=i/data.length*W,y=mid-v*mid*0.88;i===0?ctx.moveTo(x,y):ctx.lineTo(x,y);}});
  ctx.stroke();ctx.globalAlpha=1;
}}
wave(o,'{BLUE}',0.5,1.2);
wave(r,'{CYAN}',0.95,1.8);
</script></body></html>"""
        components.html(wv_html, height=140, scrolling=False)
    except Exception:
        pass

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown(f'<div class="result-label" style="color:{TEXT2}">🔊 Original</div>', unsafe_allow_html=True)
        st.audio(st.session_state.orig_audio, format="audio/wav")
    with col_b:
        st.markdown(f'<div class="result-label" style="color:{CYAN}">✨ {effect}</div>', unsafe_allow_html=True)
        st.audio(st.session_state.result_audio, format="audio/wav", autoplay=True)

    st.markdown('<div style="height:8px"></div>', unsafe_allow_html=True)
    st.download_button(
        label=f"💾  Download — {emoji} {effect}",
        data=st.session_state.result_audio,
        file_name=f"voice_{effect.replace(' ','_').replace('→','to').replace('/','_').replace('🎲','random')}.wav",
        mime="audio/wav",
        use_container_width=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(f"""
    <div class="disclaimer">
      🎙️ VoiceShift.AI · 24 Voice Effects · DSP Powered<br>
      For entertainment purposes only.
    </div>
    """, unsafe_allow_html=True)