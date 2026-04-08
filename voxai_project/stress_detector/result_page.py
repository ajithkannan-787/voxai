# -*- coding: utf-8 -*-
"""
Stress Detector - result_page.py
Result page: speedometer, transcript, emotions, stress breakdown
"""

import streamlit as st
import streamlit.components.v1 as components


def render_result_page(result: dict, dark, TEXT, TEXT2, CYAN, GREEN, RED, YELLOW, PURPLE, CARD_BG, BORDER, EFFECT_BG, BG):
    """Render the full result page."""

    level   = result["stress_level"]
    color   = result["stress_color"]
    score   = result["final_score"]
    label   = result["stress_label"]
    emoji   = result["stress_emoji"]
    text_en = result["stress_text_en"]
    text_ta = result["stress_text_ta"]

    verdict_emoji = "&#129002;" if level == "LOW" else ("&#129001;" if level == "MILD" else ("&#128992;" if level == "MODERATE" else "&#128308;"))
    face_emoji    = "&#128522;" if level == "LOW" else ("&#128528;" if level == "MILD" else ("&#128543;" if level == "MODERATE" else "&#128560;"))

    # -- Speedometer --------------------------------------
    needle_angle = -130 + (score / 15) * 260  # -130 to +130 degrees
    speed_html = f"""
<!DOCTYPE html><html><head>
<style>
  * {{margin:0;padding:0;box-sizing:border-box}}
  body {{background:transparent;display:flex;flex-direction:column;align-items:center;padding:16px 0}}
  canvas {{display:block}}
  .label {{font-family:'Sora',sans-serif;font-size:0.72rem;color:{TEXT2};margin-top:6px;text-align:center;letter-spacing:0.08em}}
</style></head><body>
<canvas id="spd" width="280" height="160"></canvas>
<div class="label">{emoji} {label} - Score {score}/15</div>
<script>
const cv  = document.getElementById('spd');
const ctx = cv.getContext('2d');
const cx  = 140, cy = 148, r = 110;

function drawArc(start, end, color, lw) {{
  ctx.beginPath();
  ctx.arc(cx, cy, r, start * Math.PI / 180, end * Math.PI / 180);
  ctx.strokeStyle = color; ctx.lineWidth = lw; ctx.lineCap = 'round';
  ctx.stroke();
}}

function drawTick(angle, len, color) {{
  const a  = angle * Math.PI / 180;
  const x1 = cx + (r - 5)  * Math.cos(a);
  const y1 = cy + (r - 5)  * Math.sin(a);
  const x2 = cx + (r - 5 - len) * Math.cos(a);
  const y2 = cy + (r - 5 - len) * Math.sin(a);
  ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2);
  ctx.strokeStyle = color; ctx.lineWidth = 2; ctx.stroke();
}}

function drawLabel(angle, text, color) {{
  const a = angle * Math.PI / 180;
  const x = cx + (r - 28) * Math.cos(a);
  const y = cy + (r - 28) * Math.sin(a);
  ctx.font = 'bold 9px Sora, sans-serif';
  ctx.fillStyle = color;
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(text, x, y);
}}

// Background track
drawArc(220, 320,  '{'rgba(105,240,174,0.25)' if dark else 'rgba(105,240,174,0.4)'}', 18);
drawArc(320, 360,  '{'rgba(255,217,125,0.25)' if dark else 'rgba(255,217,125,0.4)'}', 18);
drawArc(0,   40,   '{'rgba(255,171,64,0.25)' if dark else 'rgba(255,171,64,0.4)'}', 18);
drawArc(40,  140,  '{'rgba(255,92,122,0.25)' if dark else 'rgba(255,92,122,0.4)'}', 18);

// Colored arcs
drawArc(220, 320, '#69f0ae', 14);
drawArc(320, 360, '#ffd97d', 14);
drawArc(0,   40,  '#ffab40', 14);
drawArc(40,  140, '#ff5c7a', 14);

// Ticks
[220,245,270,295,320,345,10,35,60,85,110,135].forEach(a => drawTick(a, 8, '{'rgba(255,255,255,0.3)' if dark else 'rgba(0,0,0,0.2)'}'));

// Labels
drawLabel(255, 'LOW',   '#69f0ae');
drawLabel(330, 'MILD',  '#ffd97d');
drawLabel(25,  'MOD',   '#ffab40');
drawLabel(100, 'HIGH',  '#ff5c7a');

// Animated needle
let currentAngle = 220;
const targetAngle = {needle_angle + 220};

function animate() {{
  if (Math.abs(currentAngle - targetAngle) > 0.5) {{
    currentAngle += (targetAngle - currentAngle) * 0.08;
    requestAnimationFrame(animate);
  }} else {{
    currentAngle = targetAngle;
  }}

  // Clear needle area
  ctx.clearRect(cx - 90, cy - 130, 180, 140);

  // Redraw arcs (needle clear &#2950;&#2985;&#2980;&#3006;&#2994;)
  drawArc(220, 320, '#69f0ae', 14);
  drawArc(320, 360, '#ffd97d', 14);
  drawArc(0,   40,  '#ffab40', 14);
  drawArc(40,  140, '#ff5c7a', 14);

  // Needle
  const na = currentAngle * Math.PI / 180;
  const nx = cx + 85 * Math.cos(na);
  const ny = cy + 85 * Math.sin(na);
  ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(nx, ny);
  ctx.strokeStyle = '{color}';
  ctx.lineWidth = 3.5; ctx.lineCap = 'round'; ctx.stroke();

  // Center circle
  ctx.beginPath(); ctx.arc(cx, cy, 10, 0, Math.PI * 2);
  ctx.fillStyle = '{color}'; ctx.fill();
  ctx.beginPath(); ctx.arc(cx, cy, 5, 0, Math.PI * 2);
  ctx.fillStyle = '{'#080c14' if dark else '#fff'}'; ctx.fill();

  // Score text
  ctx.font = 'bold 22px Fraunces, serif';
  ctx.fillStyle = '{color}';
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText('{score}', cx, cy - 38);

  ctx.font = '10px Sora, sans-serif';
  ctx.fillStyle = '{TEXT2}';
  ctx.fillText('/ 15', cx, cy - 22);
}}
animate();
</script></body></html>"""

    components.html(speed_html, height=200, scrolling=False)

    # -- Verdict box ---------------------------------------
    st.markdown(f"""
    <div style="text-align:center;padding:22px 20px;margin:12px 0;
         background:{'rgba('+('105,240,174' if level=='LOW' else '255,217,125' if level=='MILD' else '255,171,64' if level=='MODERATE' else '255,92,122')+',0.08)'};
         border:2px solid {color};border-radius:20px;
         animation:fadeUp 0.5s ease both;">
      <div style="font-size:2.8rem;margin-bottom:6px">{face_emoji}</div>
      <div style="font-family:'Fraunces',serif;font-size:1.6rem;font-weight:700;color:{color}">{label}</div>
      <div style="font-size:0.88rem;color:{TEXT};margin-top:8px;line-height:1.6">{text_en}</div>
      <div style="font-size:0.82rem;color:{TEXT2};margin-top:6px;font-style:italic">{text_ta}</div>
      <div style="font-size:0.7rem;color:{TEXT2};margin-top:10px;opacity:0.7">
        Analyzed via {result.get('method','voice only')}  -  
        Duration: {result.get('voice_features',{}).get('duration_sec',0)}s
      </div>
    </div>
    """, unsafe_allow_html=True)

    # -- Voice transcript ----------------------------------
    transcript = result.get("transcript", "")
    if transcript:
        st.markdown(f"""
        <div style="background:{EFFECT_BG};border:1px solid {BORDER};
             border-left:3px solid {CYAN};border-radius:14px;
             padding:16px 18px;margin-bottom:14px;animation:fadeUp 0.6s ease both;">
          <div style="font-size:0.65rem;text-transform:uppercase;letter-spacing:0.14em;
               font-weight:700;color:{CYAN};margin-bottom:10px">&#127897; We Heard You Say...</div>
          <div style="font-size:0.9rem;line-height:1.7;color:{TEXT};
               font-style:italic">"{transcript}"</div>
          <div style="margin-top:10px;font-size:0.72rem;color:{TEXT2}">
            Language: {result.get('language','Unknown')}  -  
            Pace: {result.get('pace','Normal')}  -  
            Tone: {result.get('tone','')}
          </div>
        </div>
        """, unsafe_allow_html=True)

    # -- Emotion tags --------------------------------------
    emotions = result.get("emotions", [])
    if emotions:
        EMOTION_COLORS = {
            "anxious": "#ff6b9d", "calm": "#69f0ae", "tired": "#b39ddb",
            "sad": "#5c6bc0", "happy": "#ffd97d", "frustrated": "#ff5c7a",
            "neutral": "#7b80a0", "stressed": "#ffab40", "hopeful": "#6ee7f7",
            "overwhelmed": "#ff5c7a", "peaceful": "#69f0ae",
        }
        tags_html = '<div style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:14px">'
        for em in emotions:
            ec = EMOTION_COLORS.get(em.lower(), CYAN)
            tags_html += f"""
            <div style="padding:5px 14px;border-radius:999px;font-size:0.72rem;
                 font-weight:600;background:{'rgba('+ec.lstrip('#')[:2]+','+ec.lstrip('#')[2:4]+','+ec.lstrip('#')[4:]+',0.15)' if False else 'rgba(110,231,247,0.1)'};
                 border:1.5px solid {ec};color:{ec}">{em.title()}</div>"""
        tags_html += '</div>'
        st.markdown(tags_html, unsafe_allow_html=True)

    # -- Emotional state -----------------------------------
    emotional_state = result.get("emotional_state", "")
    if emotional_state:
        st.markdown(f"""
        <div style="display:flex;align-items:center;gap:10px;padding:10px 16px;
             background:{EFFECT_BG};border-radius:12px;margin-bottom:14px;
             border:1px solid {BORDER}">
          <span style="font-size:1.2rem">&#128173;</span>
          <div>
            <div style="font-size:0.65rem;color:{TEXT2};text-transform:uppercase;letter-spacing:0.1em">Primary emotional state</div>
            <div style="font-size:0.88rem;font-weight:600;color:{TEXT};margin-top:2px">{emotional_state}</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    # -- Gemini reasoning ----------------------------------
    reasoning = result.get("gemini_reasoning", "")
    if reasoning:
        st.markdown(f"""
        <div style="background:{EFFECT_BG};border-left:3px solid {color};
             border-radius:12px;padding:16px 18px;margin-bottom:14px;">
          <div style="font-size:0.65rem;text-transform:uppercase;letter-spacing:0.14em;
               font-weight:700;color:{color};margin-bottom:8px">&#129302; AI Analysis</div>
          <div style="font-size:0.87rem;line-height:1.75;color:{TEXT}">{reasoning}</div>
        </div>
        """, unsafe_allow_html=True)

    # -- Stress reasons ------------------------------------
    stress_reasons = result.get("stress_reasons", "")
    if stress_reasons:
        st.markdown(f"""
        <div style="background:{EFFECT_BG};border:1px solid {BORDER};
             border-radius:12px;padding:14px 18px;margin-bottom:14px;">
          <div style="font-size:0.65rem;text-transform:uppercase;letter-spacing:0.14em;
               font-weight:700;color:{TEXT2};margin-bottom:8px">&#128269; Why this stress level</div>
          <div style="font-size:0.85rem;line-height:1.7;color:{TEXT}">{stress_reasons}</div>
        </div>
        """, unsafe_allow_html=True)

    # -- Key indicators ------------------------------------
    indicators = result.get("key_indicators", "")
    if indicators:
        ind_list = [i.strip() for i in indicators.split(",") if i.strip()]
        if ind_list:
            st.markdown(f"""
            <div style="margin-bottom:14px;">
              <div style="font-size:0.65rem;text-transform:uppercase;letter-spacing:0.14em;
                   font-weight:700;color:{TEXT2};margin-bottom:8px">&#128273; Key Indicators</div>
              <div style="display:flex;flex-wrap:wrap;gap:6px">
                {''.join(f'<div style="padding:4px 12px;border-radius:8px;font-size:0.7rem;color:{TEXT2};background:{EFFECT_BG};border:1px solid {BORDER}">{i}</div>' for i in ind_list)}
              </div>
            </div>
            """, unsafe_allow_html=True)

    # -- Score breakdown -----------------------------------
    st.markdown(f"""
    <div style="background:{EFFECT_BG};border:1px solid {BORDER};
         border-radius:14px;padding:16px 18px;margin-bottom:14px;">
      <div style="font-size:0.65rem;text-transform:uppercase;letter-spacing:0.14em;
           font-weight:700;color:{TEXT2};margin-bottom:12px">&#128202; Score Breakdown</div>
    """, unsafe_allow_html=True)

    q_data   = result.get("q_score_data", {})
    v_score  = result.get("voice_score", 0)
    f_score  = result.get("final_score", 0)
    method   = result.get("method", "voice only")

    rows = [
        ("&#127897; Voice Analysis", v_score, 15, CYAN),
    ]
    if q_data.get("answered", 0) > 0:
        q_norm = round((q_data["raw_score"] / q_data["max_possible"]) * 15) if q_data["max_possible"] > 0 else 0
        rows.append((f"&#128221; Questions ({q_data['answered']} answered)", q_norm, 15, PURPLE))

    rows.append(("&#9889; Final Score", f_score, 15, color))

    for row_name, row_score, row_max, row_color in rows:
        pct = (row_score / row_max) * 100 if row_max > 0 else 0
        st.markdown(f"""
        <div style="display:flex;align-items:center;gap:12px;margin-bottom:10px">
          <div style="font-size:0.76rem;color:{TEXT};width:180px;flex-shrink:0">{row_name}</div>
          <div style="flex:1;height:8px;background:{'rgba(255,255,255,0.07)' if dark else 'rgba(0,0,0,0.07)'};border-radius:99px;overflow:hidden">
            <div style="height:100%;width:{pct}%;background:{row_color};border-radius:99px;transition:width 1s ease"></div>
          </div>
          <div style="font-size:0.72rem;color:{TEXT2};width:40px;text-align:right">{row_score}/{row_max}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # -- CTA -----------------------------------------------
    st.markdown('<div style="height:8px"></div>', unsafe_allow_html=True)
    if st.button("&#128161;  View Solutions & Relief &rarr;", use_container_width=True, key="go_solutions"):
        return "solutions"

    return None