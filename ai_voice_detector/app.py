# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import streamlit as _si
if _si.session_state.get("_pg")!="ai": _si.session_state["result"]=None;_si.session_state["_pg"]="ai"

import streamlit.components.v1 as _cbg
_cbg.html('<html><head><style>*{margin:0;padding:0}body{width:0;height:0;overflow:hidden}</style></head><body><script>(function(){var doc=window.parent.document,par=window.parent;var og=doc.getElementById("__vo_gw");if(og){og.style.left="-999px";og.style.top="-999px";}if(doc.__m_cleanup)doc.__m_cleanup();var cv=doc.getElementById("__sp_cv");if(!cv){cv=doc.createElement("canvas");cv.id="__sp_cv";cv.style.cssText="position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:999";doc.body.appendChild(cv);}cv.width=par.innerWidth||1400;cv.height=par.innerHeight||900;var ctx=cv.getContext("2d");var COLS=["#00b4ff","#0ea5e9","#38bdf8","#69f0ae","#a78bfa","#f472b6","#ffd97d","#6ee7f7","#ffffff","#00d4ff"];var sparks=[],rings=[];var running=true,lx=-1,ly=-1;function onMove(e){var dx=e.clientX-lx,dy=e.clientY-ly,spd=Math.sqrt(dx*dx+dy*dy);lx=e.clientX;ly=e.clientY;var n=Math.min(10,Math.floor(spd/3)+3);for(var i=0;i<n;i++){sparks.push({x:e.clientX+(Math.random()-0.5)*8,y:e.clientY+(Math.random()-0.5)*8,vx:(Math.random()-0.5)*6+dx*0.1,vy:(Math.random()-0.5)*6+dy*0.1-2,r:Math.random()*3+0.6,a:1,c:COLS[Math.floor(Math.random()*COLS.length)]});}if(Math.random()>0.65){rings.push({x:e.clientX,y:e.clientY,r:3,a:0.7,c:COLS[Math.floor(Math.random()*COLS.length)]});}}doc.addEventListener("mousemove",onMove);function loop(){if(!running)return;ctx.clearRect(0,0,cv.width,cv.height);for(var i=rings.length-1;i>=0;i--){var rg=rings[i];rg.r+=2.5;rg.a-=0.045;if(rg.a<=0){rings.splice(i,1);continue;}ctx.beginPath();ctx.arc(rg.x,rg.y,rg.r,0,Math.PI*2);ctx.strokeStyle=rg.c;ctx.globalAlpha=rg.a;ctx.lineWidth=1.5;ctx.shadowColor=rg.c;ctx.shadowBlur=8;ctx.stroke();ctx.globalAlpha=1;}for(var i=sparks.length-1;i>=0;i--){var s=sparks[i];s.x+=s.vx;s.y+=s.vy;s.vy+=0.12;s.vx*=0.98;s.a-=0.022;s.r*=0.97;if(s.a<=0){sparks.splice(i,1);continue;}ctx.beginPath();ctx.arc(s.x,s.y,s.r,0,Math.PI*2);ctx.fillStyle=s.c;ctx.globalAlpha=s.a;ctx.shadowColor=s.c;ctx.shadowBlur=10;ctx.fill();ctx.globalAlpha=1;}requestAnimationFrame(loop);}loop();doc.__m_cleanup=function(){running=false;doc.removeEventListener("mousemove",onMove);var el=doc.getElementById("__sp_cv");if(el)el.remove();};window.addEventListener("unload",function(){if(doc.__m_cleanup)doc.__m_cleanup();});})();</script></body></html>', height=1, scrolling=False)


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
from detector import analyze_voice

# -- PAGE CONFIG -------------------------------------------
st.set_page_config(
    page_title="AI Voice Detector",
    page_icon="🔍",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# -- SESSION STATE -----------------------------------------
for key, val in {
    "dark_mode":    False,
    "file_bytes":   None,
    "file_name":    "",
    "file_size":    "",
    "file_mime":    "audio/wav",
    "recorded_bytes": None,
    "result":       None,
}.items():
    if key not in st.session_state:
        st.session_state[key] = val

dark = st.session_state.dark_mode

# -- COLORS -----------------------------------------------
if dark:
    BG          = "#060c1a"
    CARD_BG     = "rgba(12,16,32,0.95)"
    BORDER      = "rgba(255,255,255,0.07)"
    TEXT        = "#0B1655"
    TEXT2       = "#6e7ee4"
    EFFECT_BG   = "rgba(20,26,50,0.85)"
    EFFECT_HOV  = "rgba(110,231,247,0.08)"
    TOGGLE_ICON = "☀️"
    TOGGLE_LBL  = "Light Mode"
    CARD_SHADOW = "0 8px 40px rgba(0,0,0,0.5), 0 0 0 1px rgba(110,231,247,0.1)"
else:
    BG          = "transparent"
    CARD_BG     = "rgba(255,255,255,0.98)"
    BORDER      = "rgba(92,107,192,0.14)"
    TEXT        = "#1a1d2e"
    TEXT2       = "#5c6899"
    EFFECT_BG   = "#e4e9f8"
    EFFECT_HOV  = "rgba(110,231,247,0.12)"
    TOGGLE_ICON = "🌙"
    TOGGLE_LBL  = "Dark Mode"
    CARD_SHADOW = "0 4px 24px rgba(92,107,192,0.1), 0 0 0 1px rgba(92,107,192,0.08)"

CYAN   = "#6ee7f7"
GREEN  = "#69f0ae"
RED    = "#ff5c7a"
YELLOW = "#ffd97d"
PURPLE = "#b39ddb"
BLUE   = "#5c6bc0"

# -- CSS --------------------------------------------------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600;700&family=Fraunces:ital,wght@0,700;1,400&display=swap');
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
@keyframes gradMove{{0%{{background-position:0% 50%}}50%{{background-position:100% 50%}}100%{{background-position:0% 50%}}}}
@keyframes glowRed{{0%{{box-shadow:0 0 10px rgba(255,92,122,0.3)}}50%{{box-shadow:0 0 35px rgba(255,92,122,0.7),0 0 70px rgba(255,92,122,0.3)}}100%{{box-shadow:0 0 10px rgba(255,92,122,0.3)}}}}
html,body,[data-testid="stAppViewContainer"],[data-testid="stAppViewContainer"]>.main{{
  {'animation:gradMove 20s ease infinite;background:linear-gradient(-45deg,#dbeafe,#ede9fe,#fce7f3,#d1fae5);background-size:400% 400%;' if not dark else 'background:#080c14;'}
  font-family:'Sora',sans-serif !important;color:{TEXT} !important;
}}
section[data-testid="stSidebar"],#MainMenu,footer,header,[data-testid="stToolbar"]{{display:none !important;}}
.block-container{{padding:0 20px 80px !important;max-width:720px !important;margin:0 auto !important;}}
iframe{{border:none !important;}}

.av-card{{
  background:{CARD_BG};border:1px solid {BORDER};border-radius:22px;
  padding:24px 26px;margin-bottom:14px;backdrop-filter:blur(16px);
  box-shadow:{CARD_SHADOW};animation:fadeUp 0.5s ease both;
}}
@keyframes fadeUp{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:translateY(0)}}}}
.card-label{{font-size:0.65rem;text-transform:uppercase;letter-spacing:0.14em;font-weight:700;color:{TEXT2};margin-bottom:16px;}}

.hero-emoji{{font-size:54px;display:block;text-align:center;animation:scan 2.5s ease-in-out infinite;margin-bottom:10px;}}
@keyframes scan{{0%,100%{{transform:translateY(0) scale(1)}}50%{{transform:translateY(-6px) scale(1.06)}}}}
.hero-title{{
  font-family:'Fraunces',serif;font-size:clamp(2rem,5vw,2.8rem);font-weight:700;
  text-align:center;color:{TEXT};
  {'text-shadow:0 0 50px rgba(110,231,247,0.5)' if dark else ''};
}}
.hero-title em{{font-style:italic;color:{CYAN};}}
.hero-sub{{color:{TEXT2};font-size:0.9rem;text-align:center;margin-top:8px;font-weight:300;}}
.pills{{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:14px;}}
.pill{{background:{'rgba(110,231,247,0.06)' if dark else 'rgba(92,107,192,0.07)'};border:1px solid {'rgba(110,231,247,0.18)' if dark else 'rgba(92,107,192,0.14)'};border-radius:999px;padding:5px 16px;font-size:0.73rem;color:{TEXT2};}}

div.stButton>button{{
  background:{'rgba(255,255,255,0.05)' if dark else 'rgba(92,107,192,0.07)'} !important;
  border:1px solid {BORDER} !important;border-radius:999px !important;
  padding:7px 20px !important;color:{TEXT2} !important;
  font-family:'Sora',sans-serif !important;font-size:0.82rem !important;
  font-weight:500 !important;width:auto !important;
  box-shadow:none !important;transition:all 0.2s !important;
}}
div.stButton>button:hover{{border-color:{CYAN} !important;color:{CYAN} !important;transform:translateY(-2px) !important;box-shadow:0 4px 14px rgba(110,231,247,0.2) !important;}}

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

.chip{{display:flex;align-items:center;gap:12px;background:{EFFECT_BG};border:1px solid {BORDER};border-radius:12px;padding:12px 16px;margin-bottom:10px;}}
.chip-name{{font-size:0.88rem;font-weight:600;color:{TEXT};}}
.chip-size{{font-size:0.74rem;color:{TEXT2};margin-top:2px;}}

.verdict-box{{
  border-radius:20px;padding:28px 24px;text-align:center;margin-bottom:16px;
  animation:fadeUp 0.6s ease both;
}}
.verdict-emoji{{font-size:3.5rem;display:block;margin-bottom:10px;}}
.verdict-title{{font-family:'Fraunces',serif;font-size:2rem;font-weight:700;}}
.verdict-ta{{font-size:0.85rem;margin-top:6px;opacity:0.8;}}
.verdict-score{{font-size:0.78rem;margin-top:8px;opacity:0.65;}}

.layer-row{{
  display:flex;align-items:center;gap:12px;padding:10px 0;
  border-bottom:1px solid {BORDER};
}}
.layer-row:last-child{{border-bottom:none;}}
.layer-name{{font-size:0.78rem;font-weight:600;color:{TEXT};width:160px;flex-shrink:0;}}
.layer-track{{flex:1;height:8px;background:{'rgba(255,255,255,0.07)' if dark else 'rgba(0,0,0,0.07)'};border-radius:99px;overflow:hidden;}}
.layer-fill{{height:100%;border-radius:99px;transition:width 1s ease;}}
.layer-pct{{font-size:0.72rem;color:{TEXT2};width:36px;text-align:right;}}
.layer-label{{font-size:0.65rem;color:{TEXT2};margin-top:2px;}}

.reasoning-box{{
  background:{EFFECT_BG};border-left:3px solid {CYAN};
  border-radius:12px;padding:14px 16px;
  font-size:0.85rem;line-height:1.7;color:{TEXT};margin-bottom:8px;
}}
.disclaimer{{text-align:center;font-size:0.7rem;color:{TEXT2};margin-top:20px;line-height:1.8;opacity:0.65;}}
</style>
""", unsafe_allow_html=True)

# -- BACKGROUND -------------------------------------------
if dark:
    bg_html = """<!DOCTYPE html><html><head><style>*{margin:0;padding:0}body{background:transparent;overflow:hidden}canvas{position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none}</style></head><body>
<canvas id="c"></canvas><script>
const c=document.getElementById('c'),x=c.getContext('2d');
c.width=window.innerWidth||800;c.height=window.innerHeight||600;
const P=Array.from({length:160},()=>({px:Math.random()*c.width,py:Math.random()*c.height,r:Math.random()*1.5+0.2,a:Math.random(),s:Math.random()*0.007+0.002,d:Math.random()>.5?1:-1,col:Math.random()>.75?'110,231,247':Math.random()>.5?'105,240,174':'255,255,255'}));
function draw(){x.clearRect(0,0,c.width,c.height);P.forEach(p=>{p.a+=p.s*p.d;if(p.a>=1||p.a<=0.05)p.d*=-1;p.a=Math.max(0.05,Math.min(1,p.a));x.beginPath();x.arc(p.px,p.py,p.r,0,Math.PI*2);x.fillStyle=`rgba(${p.col},${p.a})`;x.shadowColor=`rgba(${p.col},0.8)`;x.shadowBlur=p.r>1.2?8:3;x.fill();});requestAnimationFrame(draw);}draw();
</script></body></html>"""
else:
    bg_html = """<!DOCTYPE html><html><head><style>*{margin:0;padding:0}body{background:transparent;overflow:hidden}canvas{position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none}</style></head><body>
<canvas id="c"></canvas><script>
const c=document.getElementById('c'),x=c.getContext('2d');
c.width=window.innerWidth||800;c.height=window.innerHeight||600;
const B=Array.from({length:22},()=>({px:Math.random()*c.width,py:c.height+Math.random()*200,r:Math.random()*16+5,sp:Math.random()*0.45+0.15,a:Math.random()*0.1+0.04,dr:(Math.random()-.5)*.35,h:Math.random()>.5?'92,107,192':'110,231,247'}));
function draw(){x.clearRect(0,0,c.width,c.height);B.forEach(b=>{b.py-=b.sp;b.px+=b.dr;if(b.py+b.r<0){b.py=c.height+b.r;b.px=Math.random()*c.width;}const g=x.createRadialGradient(b.px,b.py,0,b.px,b.py,b.r);g.addColorStop(0,`rgba(${b.h},${b.a*1.5})`);g.addColorStop(1,`rgba(${b.h},0)`);x.beginPath();x.arc(b.px,b.py,b.r,0,Math.PI*2);x.fillStyle=g;x.fill();});requestAnimationFrame(draw);}draw();
</script></body></html>"""
components.html(bg_html, height=0, scrolling=False)

# -- TOPBAR -----------------------------------------------
st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)
col_logo, col_toggle = st.columns([6, 2])
with col_logo:
    st.markdown(
        f'<div style="font-family:\'Fraunces\',serif;font-size:1.2rem;font-weight:700;color:{TEXT}">'
        f'AI <span style="color:{CYAN}">Voice</span> Detector 🔍</div>',
        unsafe_allow_html=True
    )
with col_toggle:
    if st.button(f"{TOGGLE_ICON} {TOGGLE_LBL}"):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()

st.markdown('<div style="height:16px"></div>', unsafe_allow_html=True)

# -- HERO -------------------------------------------------
st.markdown(f"""
<div style="text-align:center;margin-bottom:36px;animation:fadeUp 0.7s ease both">
  <span class="hero-emoji">🔍</span>
  <div class="hero-title">AI or <em>Human</em>?</div>
  <p class="hero-sub">Upload or record a voice — we'll tell you if it's AI generated</p>
  <div class="pills">
    <span class="pill">🎙️ Voice Analysis</span>
    <span class="pill">🤖 VoxAI</span>
    <span class="pill">📊 5-Layer Detection</span>
    <span class="pill">🌏 EN + Tamil</span>
  </div>
</div>
""", unsafe_allow_html=True)

# -- API KEY -----------------------------------------------
st.markdown('<div class="av-card"><div class="card-label">🔑 AI API Key</div></div>', unsafe_allow_html=True)
api_key = st.text_input(
    "api_key", label_visibility="collapsed",
    type="password", placeholder="AIza... Enter your API key"
)
st.markdown(
    f'<p style="margin-top:6px;font-size:0.74rem;color:{TEXT2}">No key? <a href="https://aistudio.google.com/app/apikey" target="_blank" style="color:{CYAN}">Get one free here →</a></p>',
    unsafe_allow_html=True
)
st.markdown('</div>', unsafe_allow_html=True)

# -- AUDIO INPUT -------------------------------------------
st.markdown('<div class="av-card"><div class="card-label">🎙️ Audio Input</div></div>', unsafe_allow_html=True)

tab_upload, tab_record = st.tabs(["📁  Upload File", "🎙️  Live Record"])
audio_bytes = None

with tab_upload:
    uploaded = st.file_uploader(
        "Upload", label_visibility="collapsed",
        type=["wav", "mp3", "ogg", "m4a", "webm"],
    )
    if uploaded:
        st.session_state.file_bytes  = uploaded.read()
        st.session_state.file_name   = uploaded.name
        st.session_state.file_mime   = uploaded.type or "audio/wav"
        mb = len(st.session_state.file_bytes) / 1024 / 1024
        st.session_state.file_size   = f"{mb:.2f} MB"
        st.session_state.result      = None

    if st.session_state.file_bytes:
        st.markdown(f"""
        <div class="chip">
          <span style="font-size:1.4rem">🎵</span>
          <div>
            <div class="chip-name">{st.session_state.file_name}</div>
            <div class="chip-size">{st.session_state.file_size}</div>
          </div>
        </div>
        """, unsafe_allow_html=True)
        st.audio(st.session_state.file_bytes)
        if st.button("✕ Remove", key="rm_file"):
            st.session_state.file_bytes = None
            st.session_state.result     = None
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
            Speak naturally for best results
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
            st.session_state.result         = None
        if st.session_state.recorded_bytes:
            audio_bytes = st.session_state.recorded_bytes
            st.audio(st.session_state.recorded_bytes, format="audio/wav")
            mb = len(st.session_state.recorded_bytes) / 1024 / 1024
            st.markdown(f"""
            <div class="chip" style="margin-top:8px">
              <span style="font-size:1.4rem">🔴</span>
              <div>
                <div class="chip-name">Live Recording</div>
                <div class="chip-size">{mb:.2f} MB · Ready to analyze</div>
              </div>
            </div>
            """, unsafe_allow_html=True)
    except ImportError:
        st.warning("pip install audio-recorder-streamlit")

st.markdown('</div>', unsafe_allow_html=True)

# -- ANALYZE BUTTON ----------------------------------------
analyze = st.button("🔍  Detect Voice", use_container_width=True, key="analyze_btn")

if analyze:
    if not api_key:
        st.error("⚠️ Please enter your API key.")
    elif not audio_bytes:
        st.error("⚠️ Please upload or record a voice first.")
    else:
        fname = st.session_state.file_name or "recording.wav"
        mime  = st.session_state.file_mime if st.session_state.file_bytes and audio_bytes is st.session_state.file_bytes else "audio/wav"
        with st.spinner("Scanning voice patterns..."):
            try:
                result = analyze_voice(api_key, audio_bytes, fname, mime)
                st.session_state.result = result
            except Exception as e:
                st.session_state.result = {"error": str(e)}


# -- RESULT -----------------------------------------------
if st.session_state.result:
    result = st.session_state.result

    if "error" in result:
        st.error(f"❌ {result['error']}")
    else:
        verdict    = result["verdict"]
        verdict_en = result["verdict_en"]
        verdict_ta = result["verdict_ta"]
        color      = result["color"]
        score      = result["final_score"]
        layers     = result["layers"]

        # Verdict emoji
        v_emoji = "🤖" if verdict == "AI_VOICE" else ("👤" if verdict == "HUMAN_VOICE" else "🤔")

        # -- Main verdict box with glow
        if verdict == "AI_VOICE":
            vbg = "rgba(255,92,122,0.1)"
            vglow = "animation:glowRed 2s ease-in-out infinite"
        elif verdict == "HUMAN_VOICE":
            vbg = "rgba(105,240,174,0.08)"
            vglow = "box-shadow:0 0 30px rgba(105,240,174,0.3)"
        else:
            vbg = "rgba(255,217,125,0.08)"
            vglow = ""
        st.markdown(f"""
        <div class="verdict-box" style="background:{vbg};border:2px solid {color};{vglow}">
          <span class="verdict-emoji">{v_emoji}</span>
          <div class="verdict-title" style="color:{color}">{verdict_en}</div>
          <div class="verdict-ta" style="color:{color}">{verdict_ta}</div>
          <div class="verdict-score" style="color:{TEXT2}">AI Probability Score: {score:.0f} / 100</div>
        </div>
        """, unsafe_allow_html=True)

        # -- Circular gauge
        bar_color = RED if score >= 68 else (GREEN if score <= 38 else YELLOW)
        circ = 376.99
        offset = round(circ - (score / 100) * circ, 1)
        track = "rgba(255,255,255,0.07)" if dark else "rgba(0,0,0,0.08)"
        st.markdown(f"""
        <div class="av-card">
          <div class="card-label">📊 AI Probability Score</div>
          <div style="display:flex;flex-direction:column;align-items:center;margin:8px 0 12px">
            <svg width="160" height="160" viewBox="0 0 160 160">
              <circle cx="80" cy="80" r="60" fill="none" stroke="{track}" stroke-width="12"/>
              <circle cx="80" cy="80" r="60" fill="none" stroke="{bar_color}" stroke-width="12"
                stroke-linecap="round"
                stroke-dasharray="{circ}" stroke-dashoffset="{offset}"
                transform="rotate(-90 80 80)"
                style="transition:stroke-dashoffset 1s ease;filter:drop-shadow(0 0 8px {bar_color})"/>
              <text x="80" y="76" text-anchor="middle"
                font-family="Fraunces,serif" font-size="30" font-weight="700"
                fill="{bar_color}">{score:.0f}%</text>
              <text x="80" y="96" text-anchor="middle" font-size="11" fill="{TEXT2}">AI Probability</text>
            </svg>
            <div style="display:flex;justify-content:space-between;width:200px;font-size:0.65rem;color:{TEXT2};margin-top:6px">
              <span>👤 Human (0)</span><span>🤔 (50)</span><span>🤖 AI (100)</span>
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        # -- Layer breakdown
        st.markdown('<div class="av-card">', unsafe_allow_html=True)
        st.markdown('<div class="card-label">🔬 5-Layer Analysis Breakdown</div>', unsafe_allow_html=True)

        layer_colors = {
            "Pitch Variation":    CYAN,
            "Rhythm Consistency": PURPLE,
            "Frequency Spectrum": YELLOW,
            "Pause Patterns":     GREEN,
            "VoxAI Analysis": RED,
        }
        for layer_name, data in layers.items():
            lscore = data.get("score", 50)
            lcolor = layer_colors.get(layer_name, CYAN)
            llabel = data.get("label", "")
            ldetail = data.get("detail", "")
            st.markdown(f"""
            <div class="layer-row">
              <div>
                <div class="layer-name">{layer_name}</div>
                <div class="layer-label">{llabel}</div>
              </div>
              <div class="layer-track">
                <div class="layer-fill" style="width:{lscore}%;background:{lcolor}"></div>
              </div>
              <div class="layer-pct">{lscore:.0f}%</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # -- Gemini reasoning
        if result.get("gemini_reasoning"):
            st.markdown('<div class="av-card">', unsafe_allow_html=True)
            st.markdown('<div class="card-label">🤖 VoxAI Analysis</div>', unsafe_allow_html=True)
            st.markdown(f"""
            <div class="reasoning-box">{result["gemini_reasoning"]}</div>
            """, unsafe_allow_html=True)
            if result.get("gemini_indicators"):
                st.markdown(f"""
                <div style="font-size:0.75rem;color:{TEXT2};padding:8px 12px;background:{EFFECT_BG};border-radius:8px">
                  🔑 Key indicators: {result["gemini_indicators"]}
                </div>
                """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

        # -- Disclaimer
        st.markdown(f"""
        <div class="disclaimer">
          ⚠️ AI Voice Detector is not 100% accurate.<br>
          Results are probabilistic — always verify with human judgment.<br>
          Powered by DSP analysis + VoxAI.
        </div>
        """, unsafe_allow_html=True)