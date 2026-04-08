# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import streamlit as _si
if _si.session_state.get("_pg")!="bc": _si.session_state["result"]=None;_si.session_state["_pg"]="bc"

import streamlit.components.v1 as _cbg
_cbg.html('<html><head><style>*{margin:0;padding:0}body{width:0;height:0;overflow:hidden}</style></head><body><script>(function(){var doc=window.parent.document,par=window.parent;var og=doc.getElementById("__vo_gw");if(og){og.style.left="-999px";og.style.top="-999px";}if(doc.__m_cleanup)doc.__m_cleanup();var cv=doc.getElementById("__sp_cv");if(!cv){cv=doc.createElement("canvas");cv.id="__sp_cv";cv.style.cssText="position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:999";doc.body.appendChild(cv);}cv.width=par.innerWidth||1400;cv.height=par.innerHeight||900;var ctx=cv.getContext("2d");var COLS=["#ff6b9d","#ffb3cc","#ffd6e7"];var sparks=[],rings=[];var running=true,lx=-1,ly=-1;function onMove(e){var dx=e.clientX-lx,dy=e.clientY-ly,spd=Math.sqrt(dx*dx+dy*dy);lx=e.clientX;ly=e.clientY;var n=Math.min(8,Math.floor(spd/4)+2);for(var i=0;i<n;i++){var intensity=Math.min(1,spd/80);sparks.push({x:e.clientX+(Math.random()-0.5)*6,y:e.clientY+(Math.random()-0.5)*6,vx:(Math.random()-0.5)*5+dx*0.08,vy:(Math.random()-0.5)*5+dy*0.08-1.5,r:Math.random()*2.5+0.6,a:0.8+intensity*0.2,glow:6+intensity*10,c:COLS[Math.floor(Math.random()*COLS.length)]});}if(Math.random()>0.7){rings.push({x:e.clientX,y:e.clientY,r:3,a:0.6,c:COLS[Math.floor(Math.random()*2)]});}}doc.addEventListener("mousemove",onMove);function loop(){if(!running)return;ctx.clearRect(0,0,cv.width,cv.height);for(var i=rings.length-1;i>=0;i--){var rg=rings[i];rg.r+=2.5;rg.a-=0.04;if(rg.a<=0){rings.splice(i,1);continue;}ctx.beginPath();ctx.arc(rg.x,rg.y,rg.r,0,Math.PI*2);ctx.strokeStyle=rg.c;ctx.globalAlpha=rg.a;ctx.lineWidth=1.5;ctx.shadowColor=rg.c;ctx.shadowBlur=8;ctx.stroke();ctx.globalAlpha=1;}for(var i=sparks.length-1;i>=0;i--){var s=sparks[i];s.x+=s.vx;s.y+=s.vy;s.vy+=0.1;s.vx*=0.98;s.a-=0.025;s.r*=0.97;if(s.a<=0){sparks.splice(i,1);continue;}ctx.beginPath();ctx.arc(s.x,s.y,s.r,0,Math.PI*2);ctx.fillStyle=s.c;ctx.globalAlpha=s.a;ctx.shadowColor=s.c;ctx.shadowBlur=s.glow;ctx.fill();ctx.globalAlpha=1;}requestAnimationFrame(loop);}loop();doc.__m_cleanup=function(){running=false;doc.removeEventListener("mousemove",onMove);var el=doc.getElementById("__sp_cv");if(el)el.remove();};window.addEventListener("unload",function(){if(doc.__m_cleanup)doc.__m_cleanup();});})();</script></body></html>', height=1, scrolling=False)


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
from model_logic import analyze_baby_cry, CRY_INFO, generate_lullaby

# -- PAGE CONFIG -------------------------------------------
st.set_page_config(
    page_title="BabyCry.AI",
    page_icon="👶",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# -- SESSION STATE -----------------------------------------
for key, val in {
    "dark_mode":      False,
    "file_bytes":     None,
    "file_name":      "",
    "file_size":      "",
    "file_mime":      "audio/wav",
    "recorded_bytes": None,
    "result":         None,
    "lullaby_id":     0,
}.items():
    if key not in st.session_state:
        st.session_state[key] = val

dark = st.session_state.dark_mode

# -- COLORS -----------------------------------------------
if dark:
    BG          = "#0d0f1a"
    CARD_BG     = "rgba(18,22,42,0.92)"
    BORDER      = "rgba(255,255,255,0.08)"
    GLOW        = "rgba(255,107,157,0.18)"
    TEXT        = "#e8eaf6"
    TEXT2       = "#7b80a0"
    INP_BG      = "rgba(28,32,56,0.9)"
    INP_BORDER  = "rgba(255,255,255,0.1)"
    RESULT_BOX  = "rgba(28,32,56,0.9)"
    STEP_BG     = "rgba(28,32,56,0.6)"
    SCORE_TRACK = "rgba(255,255,255,0.07)"
    TOGGLE_ICON = "☀️"
    TOGGLE_LBL  = "Light Mode"
    CARD_SHADOW = "0 8px 32px rgba(0,0,0,0.35), 0 0 0 1px rgba(255,107,157,0.18)"
else:
    BG          = "transparent"
    CARD_BG     = "rgba(255,255,255,0.75)"
    BORDER      = "rgba(220,120,160,0.18)"
    GLOW        = "rgba(255,107,157,0.10)"
    TEXT        = "#2d1a24"
    TEXT2       = "#b06080"
    INP_BG      = "#ffe4ed"
    INP_BORDER  = "rgba(220,120,160,0.3)"
    RESULT_BOX  = "#fff0f5"
    STEP_BG     = "#ffe4ed"
    SCORE_TRACK = "rgba(220,120,160,0.15)"
    TOGGLE_ICON = "🌙"
    TOGGLE_LBL  = "Dark Mode"
    CARD_SHADOW = "0 4px 20px rgba(255,107,157,0.12), 0 0 0 1px rgba(255,107,157,0.10)"

PINK   = "#ff6b9d"
CYAN   = "#6ee7f7"
YELLOW = "#ffd97d"
PURPLE = "#b39ddb"
RED    = "#ff5c7a"

BADGE_STYLES = {
    "hunger": f"background:rgba(255,217,125,0.15);border:1.5px solid {YELLOW};color:{YELLOW}",
    "pain":   f"background:rgba(255,92,122,0.15);border:1.5px solid {RED};color:{RED}",
    "tired":  f"background:rgba(179,157,219,0.15);border:1.5px solid {PURPLE};color:{PURPLE}",
    "disc":   f"background:rgba(110,231,247,0.15);border:1.5px solid {CYAN};color:{CYAN}",
}

# -- MAIN CSS ---------------------------------------------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600;700&family=Fraunces:ital,wght@0,700;1,400&display=swap');
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
@keyframes gradMove{{0%{{background-position:0% 50%}}50%{{background-position:100% 50%}}100%{{background-position:0% 50%}}}}
@keyframes bottleTilt{{0%,100%{{transform:rotate(-12deg)}}50%{{transform:rotate(12deg)}}}}
@keyframes moonBlink{{0%,100%{{opacity:1;transform:scale(1)}}50%{{opacity:0.4;transform:scale(0.9)}}}}
@keyframes pulseRing{{0%{{transform:scale(1);opacity:1}}50%{{transform:scale(1.25);opacity:0.6}}100%{{transform:scale(1);opacity:1}}}}

*{{transition:background 0.5s ease,color 0.3s ease;}}

html,body,[data-testid="stAppViewContainer"],[data-testid="stAppViewContainer"]>.main{{
  {'animation:gradMove 20s ease infinite;background:linear-gradient(-45deg,#fce4ec,#e3f2fd,#fffde7,#f3e5f5);background-size:400% 400%;' if not dark else 'background:#0d0f1a;'}
  font-family:'Sora',sans-serif !important;color:{TEXT} !important;
}}
section[data-testid="stSidebar"],#MainMenu,footer,header,[data-testid="stToolbar"]{{
  display:none !important;visibility:hidden !important;
}}
.block-container{{padding:0 20px 80px !important;max-width:720px !important;margin:0 auto !important;}}
iframe{{border:none !important;}}

.bs-card{{
  background:{CARD_BG};border:1px solid {BORDER};border-radius:20px;
  padding:26px 28px;margin-bottom:14px;backdrop-filter:blur(16px);
  box-shadow:{CARD_SHADOW},0 0 20px rgba(255,107,157,0.08);animation:fadeUp 0.6s ease both;
  transition:transform 0.2s ease,box-shadow 0.2s ease;
}}
.bs-card:hover{{transform:translateY(-1px);box-shadow:{CARD_SHADOW},0 0 28px rgba(255,107,157,0.14);}}
@keyframes fadeUp{{from{{opacity:0;transform:translateY(16px)}}to{{opacity:1;transform:translateY(0)}}}}

.card-label{{font-size:0.67rem;text-transform:uppercase;letter-spacing:0.13em;font-weight:600;color:{TEXT2};margin-bottom:14px;}}

.hero-emoji{{font-size:52px;display:block;text-align:center;animation:wobble 3s ease-in-out infinite;margin-bottom:8px;}}
@keyframes wobble{{0%,100%{{transform:rotate(-5deg)}}50%{{transform:rotate(5deg)}}}}
.hero-title{{
  font-family:'Fraunces',serif;font-size:clamp(2rem,5vw,2.8rem);font-weight:700;
  line-height:1.1;text-align:center;color:{TEXT};
  {'text-shadow:0 0 40px rgba(255,107,157,0.5),0 0 80px rgba(255,107,157,0.2)' if dark else 'text-shadow:0 2px 16px rgba(255,107,157,0.25)'};
}}
.hero-title em{{font-style:italic;color:{PINK};}}
.hero-sub{{color:{TEXT2};font-size:0.95rem;text-align:center;margin-top:8px;font-weight:300;}}
.pills{{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:14px;}}
.pill{{
  background:{'rgba(255,255,255,0.05)' if dark else 'rgba(255,107,157,0.08)'};
  border:1px solid {BORDER};border-radius:999px;padding:4px 14px;font-size:0.74rem;color:{TEXT2};
}}

div.stButton>button{{
  background:{'rgba(255,255,255,0.06)' if dark else 'rgba(255,107,157,0.08)'} !important;
  border:1px solid {BORDER} !important;border-radius:999px !important;
  padding:7px 18px !important;color:{TEXT2} !important;
  font-family:'Sora',sans-serif !important;font-size:0.82rem !important;
  font-weight:500 !important;width:auto !important;box-shadow:none !important;transition:all 0.2s !important;
}}
div.stButton>button:hover{{border-color:{PINK} !important;color:{PINK} !important;transform:scale(1.05) translateY(-2px) !important;box-shadow:0 8px 20px rgba(255,107,157,0.3) !important;transition:all 0.2s cubic-bezier(0.34,1.56,0.64,1) !important;}}

[data-testid="stFileUploadDropzone"]{{
  background:{'rgba(28,32,56,0.6)' if dark else '#ffe4ed'} !important;
  border:2px dashed {BORDER} !important;border-radius:16px !important;padding:32px 20px !important;
}}
[data-testid="stFileUploadDropzone"]:hover{{border-color:{PINK} !important;}}
[data-testid="stFileUploader"]{{background:transparent !important;border:none !important;}}

[data-testid="stTextInput"] input{{
  background:{INP_BG} !important;border:1.5px solid {INP_BORDER} !important;
  border-radius:12px !important;color:{TEXT} !important;
  font-family:'Sora',sans-serif !important;font-size:0.88rem !important;padding:12px 16px !important;
}}
[data-testid="stTextInput"] input:focus{{border-color:{PINK} !important;box-shadow:0 0 0 3px rgba(255,107,157,0.12) !important;}}

div[data-testid="stTabs"] [data-baseweb="tab-list"]{{
  background:{'rgba(28,32,56,0.6)' if dark else '#ffe4ed'};
  border:1px solid {BORDER};border-radius:14px;padding:4px;gap:4px;
}}
div[data-testid="stTabs"] [data-baseweb="tab"]{{
  border-radius:10px !important;font-family:'Sora',sans-serif !important;
  font-weight:600 !important;color:{TEXT2} !important;background:transparent !important;
}}
div[data-testid="stTabs"] [aria-selected="true"]{{
  background:linear-gradient(135deg,{PINK},#e0456e) !important;
  color:#fff !important;box-shadow:0 4px 12px rgba(255,107,157,0.3) !important;
}}
div[data-testid="stTabs"] [data-baseweb="tab-highlight"]{{display:none;}}

.chip{{
  display:flex;align-items:center;gap:12px;
  background:{'rgba(28,32,56,0.7)' if dark else '#ffe4ed'};
  border:1px solid {BORDER};border-radius:12px;padding:12px 16px;margin-bottom:10px;
}}
.chip-name{{font-size:0.88rem;font-weight:600;color:{TEXT};}}
.chip-size{{font-size:0.74rem;color:{TEXT2};margin-top:2px;}}

.reason-text{{font-size:0.9rem;line-height:1.8;color:{TEXT};background:{RESULT_BOX};border-left:3px solid {PINK};border-radius:12px;padding:16px 18px;margin-bottom:8px;}}
.reason-text-ta{{font-size:0.9rem;line-height:1.8;color:{TEXT};background:{RESULT_BOX};border-left:3px solid {CYAN};border-radius:12px;padding:16px 18px;}}
.label-en{{font-size:0.67rem;text-transform:uppercase;letter-spacing:0.13em;font-weight:700;color:{PINK};margin-bottom:6px;margin-top:16px;}}
.label-ta{{font-size:0.67rem;text-transform:uppercase;letter-spacing:0.08em;font-weight:700;color:{CYAN};margin-bottom:6px;margin-top:16px;}}

.steps-wrap{{display:flex;flex-direction:column;gap:4px;margin-top:8px;}}
.step-item{{display:flex;align-items:flex-start;gap:12px;background:{STEP_BG};border-radius:12px;padding:12px 14px;}}
.step-num{{min-width:26px;height:26px;background:linear-gradient(135deg,{PINK},#e0456e);color:#fff;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:0.75rem;flex-shrink:0;}}
.step-num-ta{{min-width:26px;height:26px;background:linear-gradient(135deg,{CYAN},#4ac8e0);color:#0d0f1a;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:0.75rem;flex-shrink:0;}}
.step-txt{{font-size:0.87rem;color:{TEXT};line-height:1.65;padding-top:3px;}}

.score-row{{display:flex;align-items:center;gap:10px;margin-bottom:8px;}}
.score-label{{font-size:0.78rem;color:{TEXT2};width:100px;flex-shrink:0;}}
.score-track{{flex:1;height:7px;background:{SCORE_TRACK};border-radius:99px;overflow:hidden;}}
.score-fill{{height:100%;border-radius:99px;}}
.score-pct{{font-size:0.75rem;color:{TEXT2};width:36px;text-align:right;flex-shrink:0;}}

.badge{{padding:5px 14px;border-radius:999px;font-size:0.75rem;font-weight:600;display:inline-block;margin:3px;}}
.urgency-box{{
  display:inline-flex;align-items:center;gap:6px;padding:5px 14px;border-radius:999px;
  font-size:0.8rem;font-weight:600;
  background:{'rgba(255,255,255,0.06)' if dark else 'rgba(255,107,157,0.08)'};
  border:1px solid {BORDER};color:{TEXT};
}}
.detect-banner{{
  display:flex;align-items:center;gap:16px;margin-bottom:14px;padding:20px;
  background:{'rgba(255,107,157,0.08)' if dark else 'rgba(255,107,157,0.06)'};
  border:1px solid rgba(255,107,157,0.2);border-radius:16px;
}}
.detect-emoji{{font-size:3rem;flex-shrink:0;}}
.detect-name{{font-family:'Fraunces',serif;font-size:1.6rem;font-weight:700;color:{TEXT};}}
.detect-name-ta{{font-size:0.82rem;color:{TEXT2};margin-top:2px;}}

.non-cry-banner{{background:{'rgba(28,32,56,0.95)' if dark else '#ffe4ed'};border:1px solid {BORDER};border-radius:16px;padding:28px 24px;text-align:center;}}
.non-cry-emoji{{font-size:3.2rem;display:block;margin-bottom:10px;}}
.non-cry-name{{font-family:'Fraunces',serif;font-size:1.5rem;color:{TEXT};font-weight:700;margin-bottom:6px;}}
.non-cry-ta{{font-size:0.78rem;color:{TEXT2};margin-top:2px;}}
.non-cry-msg-en{{font-size:0.9rem;color:{TEXT};line-height:1.7;margin-top:12px;padding:14px 16px;background:{RESULT_BOX};border-left:3px solid {PINK};border-radius:10px;text-align:left;}}
.non-cry-msg-ta{{font-size:0.9rem;color:{TEXT};line-height:1.7;margin-top:8px;padding:14px 16px;background:{RESULT_BOX};border-left:3px solid {CYAN};border-radius:10px;text-align:left;}}

.audio-note{{font-size:0.78rem;color:{TEXT2};padding:8px 14px;background:{'rgba(255,255,255,0.04)' if dark else 'rgba(255,107,157,0.06)'};border-radius:8px;margin-top:10px;font-style:italic;}}
.api-note{{margin-top:8px;font-size:0.76rem;color:{TEXT2};}}
.api-note a{{color:{CYAN};text-decoration:none;}}
.disclaimer{{text-align:center;font-size:0.72rem;color:{TEXT2};margin-top:20px;line-height:1.7;opacity:0.7;}}
</style>
""", unsafe_allow_html=True)


# -- BACKGROUND ANIMATION — stars or bubbles ---------------
if dark:
    bg_html = f"""
<!DOCTYPE html>
<html><head><style>
  * {{margin:0;padding:0;box-sizing:border-box}}
  body {{background:transparent;overflow:hidden}}
  canvas {{position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none}}
</style></head>
<body>
<canvas id="c"></canvas>
<script>
const canvas = document.getElementById('c');
const ctx    = canvas.getContext('2d');
canvas.width  = window.innerWidth  || 800;
canvas.height = window.innerHeight || 600;

const stars = Array.from({{length: 180}}, () => ({{
  x:     Math.random() * canvas.width,
  y:     Math.random() * canvas.height,
  r:     Math.random() * 1.6 + 0.3,
  alpha: Math.random(),
  speed: Math.random() * 0.009 + 0.003,
  dir:   Math.random() > 0.5 ? 1 : -1,
  color: Math.random() > 0.85 ? 'rgba(255,200,255,' : 'rgba(255,255,255,'
}}));

function draw() {{
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  stars.forEach(s => {{
    s.alpha += s.speed * s.dir;
    if (s.alpha >= 1 || s.alpha <= 0.08) s.dir *= -1;
    s.alpha = Math.max(0.08, Math.min(1, s.alpha));
    ctx.beginPath();
    ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
    ctx.fillStyle = s.color + s.alpha + ')';
    ctx.shadowColor = s.color + '0.9)';
    ctx.shadowBlur  = s.r > 1.2 ? 8 : 3;
    ctx.fill();
  }});
  requestAnimationFrame(draw);
}}
draw();
</script>
</body></html>"""
else:
    bg_html = f"""
<!DOCTYPE html>
<html><head><style>
  * {{margin:0;padding:0;box-sizing:border-box}}
  body {{background:transparent;overflow:hidden}}
  canvas {{position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none}}
</style></head>
<body>
<canvas id="c"></canvas>
<script>
const canvas = document.getElementById('c');
const ctx    = canvas.getContext('2d');
canvas.width  = window.innerWidth  || 800;
canvas.height = window.innerHeight || 600;

const bubbles = Array.from({{length: 28}}, () => ({{
  x:     Math.random() * canvas.width,
  y:     canvas.height + Math.random() * 200,
  r:     Math.random() * 18 + 6,
  speed: Math.random() * 0.5 + 0.2,
  alpha: Math.random() * 0.18 + 0.05,
  drift: (Math.random() - 0.5) * 0.4,
  hue:   Math.random() > 0.5 ? '255,107,157' : '255,180,210'
}}));

function draw() {{
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  bubbles.forEach(b => {{
    b.y -= b.speed;
    b.x += b.drift;
    if (b.y + b.r < 0) {{
      b.y = canvas.height + b.r;
      b.x = Math.random() * canvas.width;
    }}
    const grad = ctx.createRadialGradient(b.x, b.y, 0, b.x, b.y, b.r);
    grad.addColorStop(0, `rgba(${{b.hue}},${{b.alpha * 1.5}})`);
    grad.addColorStop(1, `rgba(${{b.hue}},0)`);
    ctx.beginPath();
    ctx.arc(b.x, b.y, b.r, 0, Math.PI * 2);
    ctx.fillStyle = grad;
    ctx.fill();
  }});
  requestAnimationFrame(draw);
}}
draw();
</script>
</body></html>"""

components.html(bg_html, height=0, scrolling=False)



# -- TOPBAR -----------------------------------------------
st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)
col_logo, col_toggle = st.columns([6, 2])
with col_logo:
    st.markdown(
        f'<div style="font-family:\'Fraunces\',serif;font-size:1.2rem;font-weight:700;'
        f'color:{TEXT}">Baby<span style="color:{PINK}">Cry</span>.AI 👶</div>',
        unsafe_allow_html=True
    )
with col_toggle:
    if st.button(f"{TOGGLE_ICON} {TOGGLE_LBL}"):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()

st.markdown('<div style="height:20px"></div>', unsafe_allow_html=True)

# -- HERO -------------------------------------------------
st.markdown(f"""
<div style="text-align:center;margin-bottom:36px;animation:fadeUp 0.7s ease both">
  <span class="hero-emoji">👶</span>
  <div class="hero-title">Baby Cry <em>Analyzer</em></div>
  <p class="hero-sub">AI-powered insights · English & Tamil</p>
  <div class="pills">
    <span class="pill">🎵 Upload Audio</span>
    <span class="pill">🤖 VoxAI</span>
    <span class="pill">🌏 Bilingual</span>
    <span class="pill">📊 Smart Badges</span>
    <span class="pill">🔔 Voice Detection</span>
  </div>
</div>
""", unsafe_allow_html=True)

# -- API KEY -----------------------------------------------
st.markdown('<div class="bs-card"><div class="card-label">🔑 AI API Key</div></div>', unsafe_allow_html=True)
api_key = st.text_input(
    "api_key", label_visibility="collapsed",
    type="password", placeholder="AIza... Enter your API key"
)
st.markdown(
    f'<p class="api-note">No key? <a href="https://aistudio.google.com/app/apikey" target="_blank">Get one free here →</a></p>',
    unsafe_allow_html=True
)
st.markdown('</div>', unsafe_allow_html=True)

# -- AUDIO INPUT -------------------------------------------
st.markdown('<div class="bs-card"><div class="card-label">🎙️ Audio Input</div></div>', unsafe_allow_html=True)

tab_upload, tab_record = st.tabs(["📁  Upload File", "🎙️  Live Record"])
audio_bytes = None

with tab_upload:
    uploaded = st.file_uploader(
        "Upload audio", label_visibility="collapsed",
        type=["wav", "mp3", "ogg", "m4a", "webm"],
    )
    if uploaded:
        st.session_state.file_bytes = uploaded.read()
        st.session_state.file_name  = uploaded.name
        st.session_state.file_mime  = uploaded.type or "audio/wav"
        mb = len(st.session_state.file_bytes) / 1024 / 1024
        st.session_state.file_size  = f"{mb:.2f} MB"
        st.session_state.result     = None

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
        if st.button("✕ Remove file", key="rm_file"):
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
            🎙️ Hold device near baby · Press record · Press stop
          </div>
          <div style="font-size:0.75rem;color:{TEXT2};opacity:0.6">
            Keep mic close to baby for best results
          </div>
        </div>
        """, unsafe_allow_html=True)
        recorded = audio_recorder(
            text="", recording_color="#ff6b9d", neutral_color="#7b80a0",
            icon_name="microphone", icon_size="3x",
            pause_threshold=3.0, sample_rate=22050,
        )
        if recorded:
            st.session_state.recorded_bytes = recorded
            st.session_state.result = None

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
        st.warning("Live recording needs:  pip install audio-recorder-streamlit")

st.markdown('</div>', unsafe_allow_html=True)

# -- BABY CONTEXT ------------------------------------------
st.markdown('<div class="bs-card"><div class="card-label">👶 Baby Context — More info = better accuracy</div></div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    baby_age = st.selectbox(
        "Baby Age",
        ["Not sure", "0-3 months", "4-6 months", "7-12 months"],
    )
    last_fed_opt = st.selectbox(
        "Last Fed",
        ["Not sure", "< 1 hr ago", "1-2 hrs ago", "2-3 hrs ago", "3-4 hrs ago", "4+ hrs ago"],
    )
with col2:
    cry_duration = st.selectbox(
        "Cry Duration",
        ["Not sure", "0-2 mins", "2-5 mins", "5+ mins (continuous)", "Intermittent (on and off)"],
    )
    last_slept_opt = st.selectbox(
        "Last Slept",
        ["Not sure", "< 1 hr ago", "1-2 hrs ago", "2-3 hrs ago", "3+ hrs ago"],
    )

parent_perception = st.radio(
    "How does the cry sound to you?",
    ["Not sure", "Repetitive / Neh-like", "Sharp Screaming", "Whimpering / Breathy / Owh-like", "Fading in and out"],
    horizontal=True
)
st.markdown('</div>', unsafe_allow_html=True)

# -- ANALYZE BUTTON ----------------------------------------
analyze = st.button("✨  Analyze Cry", use_container_width=True, key="analyze_btn")

if analyze:
    if not api_key:
        st.error("⚠️ Please enter your API key.")
    elif not audio_bytes:
        st.error("⚠️ Please upload or record baby cry audio.")
    else:
        audio_mime = st.session_state.file_mime if st.session_state.file_bytes and audio_bytes is st.session_state.file_bytes else "audio/wav"
        with st.spinner("Listening to your baby..."):
            try:
                result = analyze_baby_cry(
                    api_key, audio_bytes,
                    mime_type   = audio_mime,
                    age         = baby_age,
                    last_fed    = last_fed_opt,
                    last_slept  = last_slept_opt,
                    duration    = cry_duration,
                    perception  = parent_perception,
                )
                st.session_state.lullaby_id += 1
                st.session_state.result = result
            except Exception as e:
                st.session_state.result = {"error": str(e)}

# -- RESULT -----------------------------------------------
if st.session_state.result:
    result = st.session_state.result

    if "error" in result:
        st.error(f"❌ {result['error']}")

    # -- Non-cry ------------------------------------------
    elif result["type"] == "non_cry":
        info = result["info"]
        at   = result["audio_type"]

        # Bell / Lullaby
        sound_js = """
        <script>
        (function(){
          try {
            const ctx = new (window.AudioContext||window.webkitAudioContext)();
            [880,1100,660].forEach((f,i)=>{
              const o=ctx.createOscillator(),g=ctx.createGain();
              o.connect(g);g.connect(ctx.destination);
              const t=ctx.currentTime+i*0.18;
              o.frequency.setValueAtTime(f,t);
              g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(0.28,t+0.04);
              g.gain.exponentialRampToValueAtTime(0.001,t+0.9);
              o.start(t);o.stop(t+1);
            });
            """ + ("""
            setTimeout(()=>{
              const ctx2=new(window.AudioContext||window.webkitAudioContext)();
              [523,659,784,659,784,880,784,659,523].forEach((f,i)=>{
                const o=ctx2.createOscillator(),g=ctx2.createGain();
                o.connect(g);g.connect(ctx2.destination);o.type='triangle';
                const t=ctx2.currentTime+i*0.38;
                o.frequency.setValueAtTime(f,t);
                g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(0.15,t+0.05);
                g.gain.exponentialRampToValueAtTime(0.001,t+0.35);
                o.start(t);o.stop(t+0.4);
              });
            },1300);
            """ if at == "adult_voice" else "") + """
          } catch(e){}
        })();
        </script>"""
        st.markdown(sound_js, unsafe_allow_html=True)

        st.markdown('<div class="bs-card">', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="non-cry-banner">
          <span class="non-cry-emoji">{info['emoji']}</span>
          <div class="non-cry-name">{info['name_en']}</div>
          <div class="non-cry-ta">{info['name_ta']}</div>
          <div class="non-cry-msg-en">🇬🇧 {info['message_en']}</div>
          <div class="non-cry-msg-ta">🇮🇳 {info['message_ta']}</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        if at == "adult_voice":
            st.markdown('<div class="bs-card">', unsafe_allow_html=True)
            st.markdown(f"""
            <div style="text-align:center;padding:12px 0">
              <span style="font-size:2rem">🎵</span>
              <div style="font-size:0.9rem;color:{TEXT};margin-top:8px;font-weight:600">Playing a gentle lullaby for baby…</div>
              <div style="font-size:0.8rem;color:{TEXT2};margin-top:4px">A soothing Tamil lullaby is playing 🎶</div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

    # -- Baby cry -----------------------------------------
    elif result["type"] == "baby_cry":
        info       = result["info"]
        confidence = result["confidence"]
        all_scores = result["all_scores"]
        label      = result["label"]
        audio_clue = result.get("audio_clues", "")

        # Low confidence warning
        if confidence < 55:
            st.markdown(f"""
            <div style="background:rgba(255,92,122,0.1);border:1.5px solid rgba(255,92,122,0.35);border-radius:12px;padding:12px 16px;margin-bottom:12px;display:flex;align-items:center;gap:10px">
              <span style="font-size:1.3rem">⚠️</span>
              <div>
                <div style="font-size:0.85rem;font-weight:600;color:{RED}">Low Confidence — {confidence:.0f}%</div>
                <div style="font-size:0.78rem;color:{TEXT2};margin-top:2px">AI is uncertain. Try providing more context above, or observe your baby carefully.</div>
              </div>
            </div>
            """, unsafe_allow_html=True)

        # Detection banner with dynamic animation
        anim_style = {
            "hunger":    "animation:bottleTilt 2s ease-in-out infinite",
            "tired":     "animation:moonBlink 3s ease-in-out infinite",
            "belly_pain":"animation:pulseRing 1.2s ease-in-out infinite",
            "burping":   "animation:bottleTilt 1.5s ease-in-out infinite",
            "discomfort":"animation:pulseRing 1.8s ease-in-out infinite",
        }.get(label, "")
        st.markdown('<div class="bs-card">', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="detect-banner">
          <div class="detect-emoji" style="{anim_style}">{info['emoji']}</div>
          <div>
            <div class="detect-name">{info['name_en']}</div>
            <div class="detect-name-ta">{info['name_ta']}</div>
          </div>
        </div>
        <div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center">
          <span class="badge" style="{BADGE_STYLES.get(info['badge_cls'],'')}">
            {info['badge_label']}
          </span>
          <span class="urgency-box">{info['urgency']}</span>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # 🎵 Gemini TTS Lullaby
        st.markdown('<div class="bs-card">', unsafe_allow_html=True)
        st.markdown(f'''<div class="card-label">🎵 Tamil Lullaby — Singing for your baby</div>''', unsafe_allow_html=True)

        lullaby_key = f"lullaby_{label}_{st.session_state.lullaby_id}"
        if lullaby_key not in st.session_state:
            with st.spinner("🎵 VoxAI composing & singing a Tamil lullaby…"):
                audio_out = generate_lullaby(api_key, label)
                st.session_state[lullaby_key] = audio_out

        lullaby_audio = st.session_state.get(lullaby_key)
        if lullaby_audio:
            st.markdown(f"""
            <div style="display:flex;align-items:center;gap:12px;margin-bottom:10px">
              <span style="font-size:1.8rem">🎵</span>
              <div>
                <div style="font-size:0.9rem;font-weight:600;color:{TEXT}">Tamil Lullaby + BGM — Playing</div>
                <div style="font-size:0.78rem;color:{TEXT2}">VoxAI is singing for your baby 🎶</div>
              </div>
            </div>
            """, unsafe_allow_html=True)

            # Voice — st.audio handles large WAV reliably
            st.audio(lullaby_audio, format="audio/wav", autoplay=True)

            # BGM — proper melodic loop per cry type
            color = {"tired": PURPLE, "hungry": YELLOW, "belly_pain": PURPLE,
                     "burping": CYAN, "discomfort": CYAN}.get(label, PINK)

            # Each cry type has a carefully crafted melodic pattern:
            # notes  = actual melody (Indian lullaby-style intervals)
            # dur    = duration per note in seconds
            # vol    = volume (soft background)
            # wtype  = oscillator wave type
            bgm_configs = {
                "tired": {
                    # Sa Ni Da Pa — descending soft, sleepy feel (like Sa Re Ga Ma falling)
                    "notes": [392,370,330,294,261,294,330,294],
                    "durs":  [0.9, 0.9, 0.9, 0.9, 1.2, 0.9, 0.9, 1.2],
                    "vol": 0.055, "wtype": "triangle"
                },
                "hungry": {
                    # Sa Re Ga Ma Pa — warm rising then gentle fall, hopeful feel
                    "notes": [523,587,659,523,587,659,698,523],
                    "durs":  [0.6, 0.6, 0.6, 0.8, 0.6, 0.6, 0.6, 1.0],
                    "vol": 0.060, "wtype": "triangle"
                },
                "belly_pain": {
                    # Deep low Sa Pa Sa — slow, deep, very soothing
                    "notes": [196,220,196,175,196,220,246,196],
                    "durs":  [1.0, 1.0, 1.0, 1.2, 1.0, 1.0, 1.0, 1.4],
                    "vol": 0.050, "wtype": "sine"
                },
                "burping": {
                    # Gentle Pa Ga Re Sa — rhythmic rocking pattern
                    "notes": [392,330,294,261,294,330,392,330],
                    "durs":  [0.5, 0.5, 0.5, 0.7, 0.5, 0.5, 0.5, 0.7],
                    "vol": 0.055, "wtype": "triangle"
                },
                "discomfort": {
                    # Calm Ma Ga Re Sa — reassuring, comforting fall
                    "notes": [349,330,294,261,294,330,349,294],
                    "durs":  [0.75,0.75,0.75,1.0,0.75,0.75,0.75,1.0],
                    "vol": 0.050, "wtype": "sine"
                },
            }
            cfg = bgm_configs.get(label, bgm_configs["tired"])

            bgm_html = f"""
<!DOCTYPE html><html><head>
<style>
  *{{margin:0;padding:0;box-sizing:border-box}}
  body{{background:transparent;font-family:'Sora',sans-serif;padding:8px 0}}
  .player{{background:{'rgba(28,32,56,0.8)' if dark else '#ffe4ed'};border:1px solid {'rgba(255,255,255,0.08)' if dark else 'rgba(220,120,160,0.2)'};border-radius:14px;padding:14px 18px;display:flex;align-items:center;gap:14px;}}
  .viz{{display:flex;align-items:flex-end;gap:3px;height:32px;}}
  .bar{{width:5px;border-radius:3px 3px 0 0;background:{color};opacity:0.8;height:4px;transition:height 0.1s ease;}}
  .info{{flex:1}}
  .lbl{{font-size:0.78rem;font-weight:700;color:{color};}}
  .sub{{font-size:0.72rem;color:{'#7b80a0' if dark else '#b06080'};margin-top:2px;}}
  .btns{{display:flex;gap:6px;}}
  .btn{{border:none;border-radius:8px;cursor:pointer;font-size:0.75rem;font-weight:700;padding:6px 12px;transition:all 0.2s;font-family:'Sora',sans-serif;}}
  .pbtn{{background:linear-gradient(135deg,{color},{color}bb);color:{'#0d0f1a' if color in ['#ffd97d','#6ee7f7'] else '#fff'};}}
  .sbtn{{background:{'rgba(255,255,255,0.08)' if dark else 'rgba(220,120,160,0.1)'};color:{'#7b80a0' if dark else '#b06080'};border:1px solid {'rgba(255,255,255,0.1)' if dark else 'rgba(220,120,160,0.2)'};}}
</style></head><body>
<div class="player">
  <div class="viz" id="viz">{''.join(f'<div class="bar" id="b{i}"></div>' for i in range(10))}</div>
  <div class="info">
    <div class="lbl">🎹 BGM — Background Music</div>
    <div class="sub">Mood-matched melody looping 🎶</div>
  </div>
  <div class="btns">
    <button class="btn pbtn" id="pb" onclick="toggle()">⏸</button>
    <button class="btn sbtn" onclick="stopBgm()">⏹</button>
  </div>
</div>
<script>
const NOTES = {cfg['notes']};
const DURS  = {cfg['durs']};
const VOL   = {cfg['vol']};
const WTYPE = '{cfg['wtype']}';

let ctx=null, playing=false, idx=0, bgmTimer=null, animTimer=null;
const bars = Array.from({{length:10}},(_,i)=>document.getElementById('b'+i));

function start(){{
  ctx=new(window.AudioContext||window.webkitAudioContext)();
  playing=true; schedule(); anim();
}}
function schedule(){{
  if(!playing) return;
  const i   = idx % NOTES.length;
  const f   = NOTES[i];
  const dur = DURS[i];
  idx++;
  const o=ctx.createOscillator(), g=ctx.createGain();
  o.connect(g); g.connect(ctx.destination);
  o.type=WTYPE; o.frequency.setValueAtTime(f, ctx.currentTime);
  g.gain.setValueAtTime(0, ctx.currentTime);
  g.gain.linearRampToValueAtTime(VOL, ctx.currentTime+0.06);
  g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime+dur*0.88);
  o.start(ctx.currentTime); o.stop(ctx.currentTime+dur);
  bgmTimer=setTimeout(schedule, dur*1000);
}}
function anim(){{
  if(!playing){{bars.forEach(b=>b.style.height='4px');return;}}
  bars.forEach(b=>b.style.height=(Math.random()*24+4)+'px');
  animTimer=setTimeout(anim,120);
}}
function toggle(){{
  const btn=document.getElementById('pb');
  if(playing){{playing=false;clearTimeout(bgmTimer);clearTimeout(animTimer);bars.forEach(b=>b.style.height='4px');if(ctx)ctx.suspend();btn.textContent='▶';}}
  else{{playing=true;if(ctx)ctx.resume();else start();schedule();anim();btn.textContent='⏸';}}
}}
function stopBgm(){{
  playing=false;clearTimeout(bgmTimer);clearTimeout(animTimer);
  bars.forEach(b=>b.style.height='4px');
  if(ctx){{ctx.close();ctx=null;idx=0;}}
  document.getElementById('pb').textContent='▶';
}}
window.addEventListener('load',()=>setTimeout(start,800));
</script>
</body></html>"""
            components.html(bgm_html, height=72, scrolling=False)

        else:
            st.markdown(f'''<div style="font-size:0.85rem;color:{TEXT2};padding:8px 0">
              ⚠️ Lullaby generation failed — check API key or try again
            </div>''', unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

        # Confidence
        score_colors = {"hungry": YELLOW, "belly_pain": RED, "burping": YELLOW, "discomfort": CYAN, "tired": PURPLE}
        score_emojis = {"hungry": "🍼", "belly_pain": "😣", "burping": "💨", "discomfort": "😰", "tired": "😴"}

        circ = 283.0
        offset = round(circ - (confidence / 100) * circ, 1)
        face = "😌" if confidence < 40 else ("😮" if confidence < 70 else "😭")
        st.markdown(f"""
        <div class="bs-card">
          <div class="card-label">📊 Cry-O-Meter</div>
          <div style="display:flex;flex-direction:column;align-items:center;margin:8px 0 14px">
            <div style="position:relative;width:160px;height:160px">
              <svg width="160" height="160" viewBox="0 0 160 160">
                <circle cx="80" cy="80" r="45" fill="none" stroke="{SCORE_TRACK}" stroke-width="10"/>
                <circle cx="80" cy="80" r="45" fill="none" stroke="url(#pg)" stroke-width="10"
                  stroke-linecap="round"
                  stroke-dasharray="{circ}" stroke-dashoffset="{offset}"
                  transform="rotate(-90 80 80)"
                  style="filter:drop-shadow(0 0 6px #ff6b9d);transition:stroke-dashoffset 1s ease"/>
                <defs>
                  <linearGradient id="pg" x1="0%" y1="0%" x2="100%" y2="0%">
                    <stop offset="0%" stop-color="#ffd6e7"/>
                    <stop offset="100%" stop-color="#ff6b9d"/>
                  </linearGradient>
                </defs>
                <text x="80" y="72" text-anchor="middle"
                  font-family="Fraunces,serif" font-size="26" font-weight="700"
                  fill="{PINK}">{confidence:.0f}%</text>
                <text x="80" y="92" text-anchor="middle" font-size="11" fill="{TEXT2}">confidence</text>
              </svg>
            </div>
            <div style="display:flex;justify-content:space-between;width:160px;font-size:1.1rem;margin-top:4px">
              <span title="Calm">😌</span>
              <span title="Uncertain">😮</span>
              <span title="Definite Cry">😭</span>
            </div>
            <div style="font-size:0.72rem;color:{TEXT2};margin-top:4px">Now: {face}</div>
          </div>
          <div class="card-label" style="margin-bottom:10px">All Scores</div>
        """, unsafe_allow_html=True)
        for lbl, pct in sorted(all_scores.items(), key=lambda x: x[1], reverse=True):
            c = score_colors.get(lbl, PINK)
            e = score_emojis.get(lbl, "❓")
            n = CRY_INFO.get(lbl, {}).get("name_en", lbl.replace("_"," ").title())
            st.markdown(f"""
            <div class="score-row">
              <div class="score-label">{e} {n}</div>
              <div class="score-track"><div class="score-fill" style="width:{pct}%;background:{c}"></div></div>
              <div class="score-pct">{pct:.0f}%</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # Why crying — EN + TA
        st.markdown('<div class="bs-card">', unsafe_allow_html=True)
        st.markdown('<div class="card-label">🔍 Why is baby crying?</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="label-en">🇬🇧 English</div>
        <div class="reason-text">{info['reason_en']}</div>
        <div class="label-ta">🇮🇳 Tamil · தமிழ்</div>
        <div class="reason-text-ta">{info['reason_ta']}</div>
        """, unsafe_allow_html=True)
        if audio_clue:
            st.markdown(f'<div class="audio-note">🎵 {audio_clue}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # Steps EN
        st.markdown('<div class="bs-card">', unsafe_allow_html=True)
        st.markdown('<div class="card-label">✅ What to do · English</div>', unsafe_allow_html=True)
        st.markdown('<div class="steps-wrap">', unsafe_allow_html=True)
        for i, step in enumerate(info["steps_en"], 1):
            st.markdown(f"""
            <div class="step-item">
              <div class="step-num">{i}</div>
              <div class="step-txt">{step}</div>
            </div>""", unsafe_allow_html=True)
        st.markdown('</div></div>', unsafe_allow_html=True)

        # Steps TA
        st.markdown('<div class="bs-card">', unsafe_allow_html=True)
        st.markdown(f'<div class="card-label" style="color:{CYAN}">✅ What to do · Tamil</div>', unsafe_allow_html=True)
        st.markdown('<div class="steps-wrap">', unsafe_allow_html=True)
        for i, step in enumerate(info["steps_ta"], 1):
            st.markdown(f"""
            <div class="step-item">
              <div class="step-num-ta">{i}</div>
              <div class="step-txt">{step}</div>
            </div>""", unsafe_allow_html=True)
        st.markdown('</div></div>', unsafe_allow_html=True)

        # Disclaimer
        st.markdown(f"""
        <div class="disclaimer">
          ⚕️ BabySense is an AI assistant, not a medical device.<br>
          Always consult a paediatrician for persistent or unusual crying.
        </div>
        """, unsafe_allow_html=True)