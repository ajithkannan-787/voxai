# -*- coding: utf-8 -*-
import streamlit as st
import streamlit.components.v1 as components

if not st.session_state.get("authenticated", False):
    st.switch_page("voice_lock/app.py")

# ── CSS — Streamlit containers transparent so canvas shows through ──
st.markdown("""
<style>
#MainMenu,footer,header,[data-testid="stToolbar"],
[data-testid="stSidebar"],section[data-testid="stSidebar"]{display:none!important}

/* Make ALL streamlit containers transparent — canvas is the background */
html, body,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewContainer"] > .main,
[data-testid="stAppViewContainer"] > .main > .block-container,
.stApp, .main {
    background: transparent !important;
}
/* Only body gets the dark fallback color */
body { background: #030712 !important; }

.block-container {
    padding: 1rem 2rem 4rem !important;
    max-width: 1200px !important;
    position: relative;
    z-index: 2;
}

/* Cards */
.mod-card{background:rgba(10,15,30,0.88);border:1px solid rgba(255,255,255,0.07);border-radius:20px;padding:26px 22px 18px;margin-bottom:4px;position:relative;transition:border-color 0.3s,box-shadow 0.3s,transform 0.25s;transform-style:preserve-3d;backdrop-filter:blur(4px)}
.mod-card.cyan:hover{border-color:#22d3ee66;box-shadow:0 8px 40px #22d3ee18;transform:perspective(800px) rotateX(-3deg) rotateY(2deg) translateY(-4px)}
.mod-card.amber:hover{border-color:#f59e0b66;box-shadow:0 8px 40px #f59e0b18;transform:perspective(800px) rotateX(-3deg) rotateY(2deg) translateY(-4px)}
.mod-card.pink:hover{border-color:#f472b666;box-shadow:0 8px 40px #f472b618;transform:perspective(800px) rotateX(-3deg) rotateY(2deg) translateY(-4px)}
.mod-card.purple:hover{border-color:#a78bfa66;box-shadow:0 8px 40px #a78bfa18;transform:perspective(800px) rotateX(-3deg) rotateY(2deg) translateY(-4px)}
.mod-card.green:hover{border-color:#34d39966;box-shadow:0 8px 40px #34d39918;transform:perspective(800px) rotateX(-3deg) rotateY(2deg) translateY(-4px)}
.card-badge-ready{position:absolute;top:16px;right:16px;background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.1);border-radius:99px;padding:2px 9px;font-family:monospace;font-size:0.5rem;letter-spacing:1.5px;color:#475569}
.card-badge-active{position:absolute;top:16px;right:16px;background:rgba(52,211,153,0.12);border:1px solid rgba(52,211,153,0.35);border-radius:99px;padding:2px 9px;font-family:monospace;font-size:0.5rem;letter-spacing:1.5px;color:#34d399}
.card-icon{font-size:2rem;margin-bottom:12px;display:block}
.card-title{font-size:1.1rem;font-weight:700;color:#e2e8f0;margin-bottom:7px;font-family:serif}
.card-desc{font-size:0.76rem;color:#94a3b8;line-height:1.75;margin-bottom:12px}
.card-tags{display:flex;flex-wrap:wrap;gap:5px;margin-bottom:14px}
.card-tag{border:1px solid;border-radius:99px;padding:2px 9px;font-size:0.58rem}
div[data-testid="stButton"]>button{background:rgba(255,255,255,0.03)!important;border:1px solid rgba(255,255,255,0.08)!important;border-radius:10px!important;font-family:monospace!important;font-size:0.6rem!important;letter-spacing:2px!important;color:#64748b!important;width:100%!important;padding:10px!important;transition:all 0.2s!important}
div[data-testid="stButton"]>button:hover{border-color:#22d3ee!important;color:#22d3ee!important;background:rgba(34,211,238,0.05)!important;box-shadow:0 0 16px rgba(34,211,238,0.12)!important}
.topnav{display:flex;align-items:center;justify-content:space-between;padding:14px 0;border-bottom:1px solid rgba(34,211,238,0.08);color:#e2e8f0}
.nav-logo{font-family:monospace;font-size:1rem;letter-spacing:5px;color:#fff;text-shadow:0 0 14px rgba(34,211,238,0.5)}
.nav-logo span{color:#22d3ee}
.nav-status{display:flex;align-items:center;gap:6px;font-family:monospace;font-size:0.58rem;color:#34d399;letter-spacing:2px}
.status-dot{width:7px;height:7px;border-radius:50%;background:#34d399;box-shadow:0 0 8px #34d399;animation:blink 2s ease-in-out infinite}
@keyframes blink{0%,100%{opacity:1}50%{opacity:0.3}}
.hero{text-align:center;padding:36px 0 28px}
.hero-title{font-family:serif;font-size:clamp(1.8rem,4.5vw,3rem);font-weight:700;color:#fff;text-shadow:0 0 50px rgba(34,211,238,0.3);margin-bottom:10px;line-height:1.2}
.hero-title em{font-style:italic;color:#22d3ee}
.hero-sub{color:#64748b;font-size:0.88rem;margin-bottom:18px}
.hero-badge{display:inline-flex;align-items:center;gap:8px;background:rgba(52,211,153,0.06);border:1px solid rgba(52,211,153,0.2);border-radius:99px;padding:6px 18px;font-family:monospace;font-size:0.6rem;letter-spacing:2px;color:#34d399}
.section-label{font-family:monospace;font-size:0.56rem;letter-spacing:4px;color:#334155;text-transform:uppercase;margin-bottom:18px;margin-top:8px}
</style>
""", unsafe_allow_html=True)

# ── STARS + MOUSE TRACKER via components.html ─────────────
components.html("""
<!DOCTYPE html>
<html>
<head>
<style>
* { margin:0; padding:0; }
body { background:transparent; overflow:hidden; width:1px; height:1px; }
</style>
</head>
<body>
<script>
(function() {
  var par = window.parent;
  var doc = par.document;

  // Cleanup old instances + listeners
  ['__vo_cv'].forEach(function(id) {
    var el = doc.getElementById(id);
    if (el) el.remove();
  });
  if (doc.__vo_cleanup) doc.__vo_cleanup();

  // ── STAR CANVAS (z-index:1, behind content z-index:2) ────
  var cv = doc.createElement('canvas');
  cv.id = '__vo_cv';
  cv.style.cssText = [
    'position:fixed','top:0','left:0',
    'width:100%','height:100%',
    'pointer-events:none',
    'z-index:1'          /* above body(0), below Streamlit content(2) */
  ].join(';');
  cv.width  = par.innerWidth  || 1400;
  cv.height = par.innerHeight || 900;
  doc.body.prepend(cv);

  var ctx = cv.getContext('2d');
  var COLS = ['110,231,247','167,139,250','244,114,182','52,211,153','255,255,255'];
  var stars = [];
  for (var i = 0; i < 180; i++) {
    stars.push({
      x:   Math.random() * cv.width,
      y:   Math.random() * cv.height,
      r:   Math.random() * 1.6 + 0.2,
      a:   Math.random(),
      sp:  Math.random() * 0.008 + 0.002,
      dir: Math.random() > 0.5 ? 1 : -1,
      c:   COLS[Math.floor(Math.random() * COLS.length)]
    });
  }

  // ── MOUSE GLOW (soft radial, z-index:1) ─────────────────

  // cursor dot removed

  var mx = -1, my = -1;
  var running = true;

  function onMove(e) {
    mx = e.clientX; my = e.clientY;

  }
  function onLeave() {
    mx = -1; my = -1;

  }
  function onResize() {
    cv.width  = par.innerWidth;
    cv.height = par.innerHeight;
  }

  doc.addEventListener('mousemove', onMove);
  doc.addEventListener('mouseleave', onLeave);
  par.addEventListener('resize', onResize);

  doc.__vo_cleanup = function() {
    running = false;
    doc.removeEventListener('mousemove', onMove);
    doc.removeEventListener('mouseleave', onLeave);
    par.removeEventListener('resize', onResize);
  };


  // Bubble effect on mouse move
  var bubbles = [];
  var COLS = ['34,211,238','167,139,250','244,114,182','52,211,153','255,217,125'];

  // Each star: appear → wait → pop → spread
  doc.addEventListener('mousemove', function(e) {
    if (Math.random() > 0.55) return;
    bubbles.push({
      x: e.clientX, y: e.clientY,
      ox: e.clientX, oy: e.clientY,
      r: Math.random() * 3 + 1.5,
      a: 1.0,
      phase: 'wait',        // wait → pop
      waitTick: Math.floor(Math.random() * 18) + 10,
      tick: 0,
      vx: 0, vy: 0,
      c: COLS[Math.floor(Math.random() * COLS.length)]
    });
    if (bubbles.length > 150) bubbles.splice(0, 5);
  });

  // ── ANIMATION LOOP ───────────────────────────────────────
  function loop() {
    if (!running) return;
    ctx.clearRect(0, 0, cv.width, cv.height);

    // Draw star-pop effect
    for (var i = bubbles.length - 1; i >= 0; i--) {
      var b = bubbles[i];
      b.tick++;

      if (b.phase === 'wait') {
        // Sit at cursor position, twinkle
        b.a = 0.6 + 0.4 * Math.sin(b.tick * 0.4);
        if (b.tick >= b.waitTick) {
          // POP — assign outward velocities to 6 mini stars
          b.phase = 'pop';
          b.children = [];
          for (var j = 0; j < 6; j++) {
            var ang = (Math.PI * 2 / 6) * j + Math.random() * 0.3;
            var spd = Math.random() * 3.5 + 1.5;
            b.children.push({
              x: b.ox, y: b.oy,
              vx: Math.cos(ang) * spd,
              vy: Math.sin(ang) * spd,
              r: Math.random() * 1.8 + 0.6,
              a: 1.0
            });
          }
        }
        // Draw waiting star
        ctx.beginPath();
        ctx.arc(b.x, b.y, b.r, 0, Math.PI * 2);
        ctx.fillStyle = 'rgba(' + b.c + ',' + b.a + ')';
        ctx.shadowColor = 'rgba(' + b.c + ',0.9)';
        ctx.shadowBlur = 12;
        ctx.fill();
        ctx.globalAlpha = 1;
      } else {
        // POP phase — spread children
        var alive = false;
        for (var j = 0; j < b.children.length; j++) {
          var ch = b.children[j];
          ch.x += ch.vx; ch.y += ch.vy;
          ch.vx *= 0.92; ch.vy *= 0.92;
          ch.a -= 0.035;
          if (ch.a <= 0) continue;
          alive = true;
          ctx.beginPath();
          ctx.arc(ch.x, ch.y, ch.r, 0, Math.PI * 2);
          ctx.fillStyle = 'rgba(' + b.c + ',' + ch.a + ')';
          ctx.shadowColor = 'rgba(' + b.c + ',0.8)';
          ctx.shadowBlur = 8;
          ctx.fill();
          ctx.globalAlpha = 1;
        }
        if (!alive) { bubbles.splice(i, 1); continue; }
      }
    }

    for (var i = 0; i < stars.length; i++) {
      var s = stars[i];
      if (mx > 0) {
        var dx = s.x - mx, dy = s.y - my;
        var d  = Math.sqrt(dx*dx + dy*dy);
        if (d < 200) { s.x += (mx-s.x)*0.0009; s.y += (my-s.y)*0.0009; }
      }
      s.a += s.sp * s.dir;
      if (s.a >= 1 || s.a <= 0.04) s.dir *= -1;
      s.a = Math.min(1, Math.max(0.04, s.a));
      ctx.beginPath();
      ctx.arc(s.x, s.y, s.r, 0, Math.PI*2);
      ctx.fillStyle   = 'rgba('+s.c+','+s.a+')';
      ctx.shadowColor = 'rgba('+s.c+',0.9)';
      ctx.shadowBlur  = s.r > 1.2 ? 10 : 4;
      ctx.fill();
    }
    requestAnimationFrame(loop);
  }
  loop();
})();
</script>
</body>
</html>
""", height=1, scrolling=False)

# ── NAV ───────────────────────────────────────────────────
st.markdown("""
<div class="topnav">
  <div class="nav-logo">VOICE<span>OS</span></div>
  <div class="nav-status"><div class="status-dot"></div>AUTHENTICATED</div>
</div>
""", unsafe_allow_html=True)

# ── HERO ──────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-title">THE ADVANCED AI<br><em>VOICE ECOSYSTEM</em></div>
  <div class="hero-sub">AI-powered voice tools - all in one place</div>
  <div class="hero-badge">&#128275;&nbsp;COMMANDER &nbsp;&middot;&nbsp; VOICE AUTHENTICATED</div>
</div>
<div class="section-label">&#9670; AVAILABLE MODULES</div>
""", unsafe_allow_html=True)

# ── MODULE DATA ───────────────────────────────────────────
MODULES = [
    {"icon":"&#128269;","title":"AI Voice Detector","cls":"cyan","color":"#22d3ee",
     "desc":"Detect if a voice is AI-generated or human. 5-layer DSP analysis + VoxAI.",
     "tags":[("VoxAI","#22d3ee"),("5-Layer","#22d3ee"),("EN+TA","#22d3ee")],
     "page":"ai_voice_detector/app.py","active":False},
    {"icon":"&#128118;","title":"Baby Cry Analyzer","cls":"amber","color":"#f59e0b",
     "desc":"Identify baby cries - hunger, pain, tiredness. Plays Tamil lullabies automatically.",
     "tags":[("Smart Detection","#f59e0b"),("Lullaby","#f59e0b"),("Tamil","#f59e0b")],
     "page":"baby_cry/app.py","active":False},
    {"icon":"&#129496;","title":"Stress Detector","cls":"pink","color":"#f472b6",
     "desc":"Voice-based stress analysis with questions and personalised relief solutions.",
     "tags":[("Voice","#f472b6"),("Questions","#f472b6"),("Solutions","#f472b6")],
     "page":"stress_detector/app.py","active":False},
    {"icon":"&#127897;","title":"Voice Changer","cls":"purple","color":"#a78bfa",
     "desc":"24 voice effects - Robot, Alien, Helium, Echo and more. Download transformed audio.",
     "tags":[("24 Effects","#a78bfa"),("Fine Tune","#a78bfa"),("Download","#a78bfa")],
     "page":"voice_changer/voice_app.py","active":False},
    {"icon":"&#128737;","title":"Voice Lock","cls":"green","color":"#34d399",
     "desc":"Biometric voice authentication - speak the passphrase to unlock. You just used this!",
     "tags":[("Auth","#34d399"),("Speech","#34d399"),("Real-time","#34d399")],
     "page":"voice_lock/app.py","active":True},
]

def card_html(m):
    badge = '<span class="card-badge-active">ACTIVE</span>' if m["active"] else '<span class="card-badge-ready">READY</span>'
    tags  = "".join(
        '<span class="card-tag" style="border-color:'+c+'44;color:'+c+'aa">'+t+'</span>'
        for t,c in m["tags"]
    )
    return (
        '<div class="mod-card '+m['cls']+'">'
        +badge
        +'<span class="card-icon">'+m['icon']+'</span>'
        +'<div class="card-title">'+m['title']+'</div>'
        +'<div class="card-desc">'+m['desc']+'</div>'
        +'<div class="card-tags">'+tags+'</div>'
        +'</div>'
    )

# Row 1 - 3 cards
c1,c2,c3 = st.columns(3, gap="medium")
for col,m in zip([c1,c2,c3], MODULES[:3]):
    with col:
        st.markdown(card_html(m), unsafe_allow_html=True)
        if st.button("LAUNCH", key="L_"+m['title']):
            st.switch_page(m["page"])

st.markdown('<div style="height:4px"></div>', unsafe_allow_html=True)

# Row 2 - 2 cards centered
_,c4,c5,_ = st.columns([0.5,1,1,0.5], gap="medium")
for col,m in zip([c4,c5], MODULES[3:]):
    with col:
        st.markdown(card_html(m), unsafe_allow_html=True)
        if m["active"]:
            st.markdown('<p style="font-size:0.56rem;color:#334155;text-align:center;font-family:monospace;letter-spacing:2px">CURRENTLY ACTIVE</p>', unsafe_allow_html=True)
        else:
            if st.button("LAUNCH", key="L_"+m['title']):
                st.switch_page(m["page"])

# ── LOCK BUTTON bottom center ─────────────────────────────
st.markdown('<div style="height:40px"></div>', unsafe_allow_html=True)
st.markdown("""
<style>
.lkbtn>button{
    background:transparent!important;
    border:1px solid rgba(248,113,113,0.25)!important;
    color:rgba(248,113,113,0.5)!important;
    border-radius:99px!important;padding:7px 28px!important;
    font-size:0.58rem!important;width:auto!important;letter-spacing:2px!important
}
.lkbtn>button:hover{
    border-color:#f87171!important;color:#f87171!important;
    box-shadow:0 0 14px rgba(248,113,113,0.15)!important
}
</style>""", unsafe_allow_html=True)
_,mid,_ = st.columns([2,1,2])
with mid:
    st.markdown('<div class="lkbtn">', unsafe_allow_html=True)
    if st.button("LOCK SYSTEM", key="logout"):
        st.session_state.authenticated = False
        st.switch_page("voice_lock/app.py")
    st.markdown('</div>', unsafe_allow_html=True)
