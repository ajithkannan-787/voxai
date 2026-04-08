# -*- coding: utf-8 -*-
"""
Stress Detector - solutions.py
Solutions page: accordion-style sections user can open/close
Sections: Solutions, Breathing, Comedy, Songs, Game, Affirmations, Helpline
"""

import streamlit as st
import streamlit.components.v1 as components
import random
from questions import SOLUTIONS, BREATHING_TECHNIQUES, GAMES, AFFIRMATIONS


# -- TAMIL + ENGLISH QUOTES --------------------------------

QUOTES = [
    {"en": "You are stronger than you think. &#128170;",           "ta": "&#2984;&#3008; &#2984;&#3007;&#2985;&#3016;&#2965;&#3021;&#2965;&#3007;&#2993;&#2980;&#3016; &#2997;&#3007;&#2975; &#2997;&#2994;&#3007;&#2990;&#3016;&#2991;&#3006;&#2985;&#2997;&#2985;&#3021;. &#128170;"},
    {"en": "Every storm runs out of rain. &#9728;",              "ta": "&#2958;&#2994;&#3021;&#2994;&#3006; &#2986;&#3009;&#2991;&#2994;&#3009;&#2990;&#3021; &#2962;&#2992;&#3009; &#2984;&#3006;&#2995;&#3021; &#2984;&#3007;&#2993;&#3021;&#2965;&#3009;&#2990;&#3021;. &#9728;"},
    {"en": "You've survived 100% of your worst days. &#127775;",   "ta": "&#2953;&#2985;&#3021; &#2990;&#3019;&#2970;&#2990;&#3006;&#2985; &#2984;&#3006;&#2975;&#3021;&#2965;&#2995;&#3016; &#2958;&#2994;&#3021;&#2994;&#3006;&#2990;&#3021; &#2980;&#3006;&#2979;&#3021;&#2975;&#3007; &#2997;&#2984;&#3021;&#2980;&#3006;&#2991;&#3021;. &#127775;"},
    {"en": "It's okay to not be okay sometimes. &#128153;",        "ta": "&#2970;&#3007;&#2994; &#2984;&#3015;&#2992;&#2990;&#3021; &#2970;&#2992;&#3007;&#2991;&#3007;&#2994;&#3021;&#2994;&#3006;&#2990;&#2994;&#3021; &#2951;&#2992;&#3009;&#2965;&#3021;&#2965;&#2994;&#3006;&#2990;&#3021; - &#2949;&#2980;&#3009; normal&#2980;&#3006;&#2985;&#3021;. &#128153;"},
    {"en": "Small steps forward are still steps forward. &#128694;","ta": "&#2970;&#3007;&#2985;&#3021;&#2985; &#2949;&#2975;&#3007;&#2965;&#2995;&#3009;&#2990;&#3021; &#2990;&#3009;&#2985;&#3021;&#2985;&#3019;&#2965;&#3021;&#2965;&#3007;&#2991; &#2949;&#2975;&#3007;&#2965;&#2995;&#3015;. &#128694;"},
    {"en": "You matter more than you know. ❤",             "ta": "&#2984;&#3008; &#2984;&#3007;&#2985;&#3016;&#2965;&#3021;&#2965;&#3007;&#2993;&#2980;&#3016; &#2997;&#3007;&#2975; &#2990;&#2980;&#3007;&#2986;&#3021;&#2986;&#3009;&#2990;&#3007;&#2965;&#3021;&#2965;&#2997;&#2985;&#3021;. ❤"},
    {"en": "Rest is not giving up - it's recharging. &#128267;",   "ta": "&#2963;&#2991;&#3021;&#2997;&#3009; &#2980;&#3019;&#2994;&#3021;&#2997;&#3007; &#2951;&#2994;&#3021;&#2994; - &#2949;&#2980;&#3009; recharge &#2986;&#2979;&#3021;&#2993;&#2980;&#3009;. &#128267;"},
    {"en": "One day at a time. You've got this. &#127749;",        "ta": "&#2962;&#2992;&#3009; &#2984;&#3006;&#2995;&#3016; &#2962;&#2992;&#3009; &#2984;&#3006;&#2995;&#3006; &#2986;&#3006;&#2992;&#3021;. &#2984;&#3008; &#2970;&#3014;&#2991;&#3021;&#2997;&#3006;&#2991;&#3021;. &#127749;"},
    {"en": "Asking for help is a sign of strength. &#129309;",     "ta": "&#2953;&#2980;&#2997;&#3007; &#2965;&#3015;&#2975;&#3021;&#2986;&#2980;&#3009; &#2997;&#2994;&#3007;&#2990;&#3016;&#2991;&#3007;&#2985;&#3021; &#2949;&#2975;&#3016;&#2991;&#3006;&#2995;&#2990;&#3021;. &#129309;"},
    {"en": "Your feelings are valid. Always. &#127807;",           "ta": "&#2953;&#2985;&#3021; &#2953;&#2979;&#2992;&#3021;&#2997;&#3009;&#2965;&#2995;&#3021; &#2958;&#2986;&#3021;&#2986;&#2997;&#3009;&#2990;&#3021; &#2953;&#2979;&#3021;&#2990;&#3016;&#2991;&#3006;&#2985;&#2997;&#3016;. &#127807;"},
]

# -- YOUTUBE PLAYLISTS -------------------------------------

YOUTUBE_PLAYLISTS = {
    "LOW":      {"label": "Happy & Chill Vibes &#127925;",      "url": "https://www.youtube.com/results?search_query=happy+tamil+songs+playlist"},
    "MILD":     {"label": "Calm & Relaxing Tamil Songs &#127926;", "url": "https://www.youtube.com/results?search_query=relaxing+tamil+songs+stress+relief"},
    "MODERATE": {"label": "Soothing & Peaceful Music &#129496;",  "url": "https://www.youtube.com/results?search_query=soothing+tamil+meditation+music"},
    "HIGH":     {"label": "Healing & Comfort Songs &#128153;",    "url": "https://www.youtube.com/results?search_query=healing+tamil+songs+emotional+support"},
}

# -- BGM CONFIGS -------------------------------------------

BGM_CONFIGS = {
    "LOW":      {"notes": [523,587,659,523,587,659,698,523], "durs": [0.5,0.5,0.5,0.7,0.5,0.5,0.5,0.8], "vol": 0.06, "type": "triangle"},
    "MILD":     {"notes": [392,440,392,349,392,440,523,440], "durs": [0.7,0.7,0.7,0.9,0.7,0.7,0.7,1.0], "vol": 0.055, "type": "triangle"},
    "MODERATE": {"notes": [261,294,261,246,261,294,329,294], "durs": [0.9,0.9,0.9,1.1,0.9,0.9,0.9,1.2], "vol": 0.05,  "type": "sine"},
    "HIGH":     {"notes": [196,220,196,175,196,220,246,196], "durs": [1.1,1.1,1.1,1.3,1.1,1.1,1.1,1.4], "vol": 0.045, "type": "sine"},
}

# -- COMEDY CATEGORIES -------------------------------------

COMEDY_CATEGORIES = {
    "&#128514; Jokes":       "Write 3 funny, clean Tamil jokes. Make them witty and relatable to daily life stress.",
    "&#128214; Story":       "Write a short funny Tamil story (10-12 lines) about everyday stress that ends with a laugh.",
    "&#127917; Skit":        "Write a short funny Tamil dialogue (skit) between two friends about a stressful situation.",
    "&#127775; Motivation":  "Write a powerful motivational message in Tamil (8-10 lines) for someone feeling stressed.",
    "&#129496; Calm":        "Write a peaceful, calming Tamil paragraph that helps someone feel at ease and relaxed.",
    "&#128170; Pep Talk":    "Write an energetic, encouraging Tamil pep talk (8-10 lines) to boost someone's confidence.",
}


def _generate_comedy(api_key: str, category: str, level: str) -> str:
    """Generate Tamil comedy/story/motivation using Gemini."""
    try:
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=api_key, http_options={"api_version": "v1"})
        base   = COMEDY_CATEGORIES.get(category, COMEDY_CATEGORIES["&#128514; Jokes"])
        seed   = random.randint(1, 99999)

        prompt = f"""{base}

The person has {level.lower()} stress level.
Make the content appropriate and helpful for their current state.
Write ONLY in Tamil (&#2980;&#2990;&#3007;&#2996;&#3021;). No English. No transliteration.
Make it fresh and original (seed: {seed}).
Format nicely with line breaks."""

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(temperature=0.9)
        )
        return response.text.strip()
    except Exception as e:
        return f"Content generate &#2950;&#2965;&#2994; - &#2990;&#3008;&#2979;&#3021;&#2975;&#3009;&#2990;&#3021; try &#2986;&#2979;&#3021;&#2979;&#3009;&#2969;&#3021;&#2965;. ({e})"


def _generate_tts_song(api_key: str, level: str) -> bytes | None:
    """Generate mood-matched Tamil song via Gemini TTS."""
    try:
        import base64, io, struct
        from google import genai
        from google.genai import types

        moods = {
            "LOW":      "happy and cheerful",
            "MILD":     "calm and soothing",
            "MODERATE": "comforting and reassuring",
            "HIGH":     "deeply healing and warm",
        }
        mood   = moods.get(level, "calm")
        seed   = random.randint(1, 99999)

        # Step 1 - generate lyrics
        client_text = genai.Client(api_key=api_key, http_options={"api_version": "v1"})
        lyrics_resp = client_text.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"""Write a short, beautiful Tamil song (3 stanzas of 4 lines) with a {mood} mood.
Use traditional Tamil words, poetic language. Only Tamil lyrics, no English (seed: {seed})."""
        )
        lyrics = lyrics_resp.text.strip()

        # Step 2 - sing it
        client_tts = genai.Client(api_key=api_key, http_options={"api_version": "v1alpha"})
        tts_resp   = client_tts.models.generate_content(
            model="gemini-2.5-flash-preview-tts",
            contents=f"Sing this Tamil song slowly, softly and melodically:\n\n{lyrics}",
            config=types.GenerateContentConfig(
                response_modalities=["AUDIO"],
                speech_config=types.SpeechConfig(
                    voice_config=types.VoiceConfig(
                        prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name="Aoede")
                    )
                ),
            ),
        )

        if not (tts_resp.candidates and
                tts_resp.candidates[0].content and
                tts_resp.candidates[0].content.parts):
            return None

        part      = tts_resp.candidates[0].content.parts[0].inline_data
        raw_data  = part.data
        mime      = part.mime_type

        if "wav" in mime.lower():
            return base64.b64decode(raw_data) if isinstance(raw_data, str) else raw_data

        # PCM &rarr; WAV
        sr = 24000
        if "rate=" in mime:
            try: sr = int(mime.split("rate=")[-1].split(";")[0])
            except: pass
        if isinstance(raw_data, str):
            raw_data = base64.b64decode(raw_data)

        buf = io.BytesIO()
        data_size   = len(raw_data)
        byte_rate   = sr * 2
        buf.write(b"RIFF"); buf.write(struct.pack("<I", 36 + data_size))
        buf.write(b"WAVE"); buf.write(b"fmt ")
        buf.write(struct.pack("<I", 16)); buf.write(struct.pack("<H", 1))
        buf.write(struct.pack("<H", 1)); buf.write(struct.pack("<I", sr))
        buf.write(struct.pack("<I", byte_rate)); buf.write(struct.pack("<H", 2))
        buf.write(struct.pack("<H", 16)); buf.write(b"data")
        buf.write(struct.pack("<I", data_size)); buf.write(raw_data)
        return buf.getvalue()

    except Exception as e:
        print(f"TTS error: {e}")
        return None


def init_solutions_state():
    defaults = {
        "sol_open":      set(),
        "sol_quote_idx": random.randint(0, len(QUOTES) - 1),
        "sol_comedy":    {},   # {category: generated_text}
        "sol_song":      None,
        "sol_song_gen":  False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def render_solutions_page(result: dict, api_key: str, dark, TEXT, TEXT2, CYAN, GREEN, RED, YELLOW, PURPLE, CARD_BG, BORDER, EFFECT_BG, BG):
    """Render the full solutions page with accordion sections."""
    init_solutions_state()

    level = result.get("stress_level", "MILD")
    color = result.get("stress_color", CYAN)

    # -- Page header ---------------------------------------
    st.markdown(f"""
    <div style="text-align:center;margin-bottom:24px;animation:fadeUp 0.5s ease both">
      <div style="font-size:2.5rem;margin-bottom:8px">&#128161;</div>
      <div style="font-family:'Fraunces',serif;font-size:1.6rem;font-weight:700;color:{TEXT}">
        Your Relief Kit
      </div>
      <div style="font-size:0.85rem;color:{TEXT2};margin-top:6px">
        Tap any card to open  -  Tap again to close
      </div>
    </div>
    """, unsafe_allow_html=True)

    # -- Section cards grid --------------------------------
    SECTIONS = [
        {"key": "solutions",     "emoji": "&#127919;", "title": "Solutions",        "subtitle": "Immediate  -  Today  -  This week"},
        {"key": "breathing",     "emoji": "&#129729;", "title": "Breathing",         "subtitle": "Guided breathing exercise"},
        {"key": "comedy",        "emoji": "&#128514;", "title": "Comedy & Stories",  "subtitle": "Tamil fun & motivation"},
        {"key": "songs",         "emoji": "&#127925;", "title": "Music & Songs",     "subtitle": "Mood-matched music"},
        {"key": "game",          "emoji": "&#127918;", "title": "Mini Game",         "subtitle": "Stress relief game"},
        {"key": "affirmations",  "emoji": "&#128172;", "title": "Affirmations",      "subtitle": "EN + Tamil quotes"},
    ]
    if level == "HIGH":
        SECTIONS.append({"key": "helpline", "emoji": "&#128222;", "title": "Helpline", "subtitle": "Professional support"})

    # Grid of cards
    cols = st.columns(3)
    for i, sec in enumerate(SECTIONS):
        with cols[i % 3]:
            is_open  = sec["key"] in st.session_state.sol_open
            border_c = f"2px solid {color}" if is_open else f"1.5px solid {BORDER}"
            bg_c     = f"{'rgba(110,231,247,0.1)' if dark else 'rgba(110,231,247,0.12)'}" if is_open else EFFECT_BG
            glow     = f"box-shadow:0 0 0 2px {color},0 4px 20px rgba(110,231,247,0.15);" if is_open else ""
            st.markdown(f"""
            <div style="background:{bg_c};border:{border_c};border-radius:16px;
                 padding:14px 10px;text-align:center;margin-bottom:8px;
                 cursor:pointer;{glow}transition:all 0.2s;
                 animation:fadeUp 0.4s ease both;">
              <div style="font-size:1.8rem;margin-bottom:5px">{sec['emoji']}</div>
              <div style="font-size:0.72rem;font-weight:700;color:{''+color if is_open else TEXT}">{sec['title']}</div>
              <div style="font-size:0.6rem;color:{TEXT2};margin-top:2px">{sec['subtitle']}</div>
              {'<div style="font-size:0.6rem;color:'+color+';margin-top:4px;font-weight:700">^ Open</div>' if is_open else '<div style="font-size:0.6rem;color:'+TEXT2+';margin-top:4px">v Tap to open</div>'}
            </div>
            """, unsafe_allow_html=True)
            if st.button("Open" if not is_open else "Close", key=f"sol_toggle_{sec['key']}"):
                if is_open:
                    st.session_state.sol_open.discard(sec["key"])
                else:
                    st.session_state.sol_open.add(sec["key"])
                st.rerun()

    st.markdown('<div style="height:8px"></div>', unsafe_allow_html=True)

    # -- Render open sections ------------------------------
    for sec in SECTIONS:
        if sec["key"] not in st.session_state.sol_open:
            continue

        st.markdown(f"""
        <div style="border:1.5px solid {BORDER};border-radius:18px;padding:20px 20px;
             margin-bottom:12px;background:{CARD_BG};
             animation:slideDown 0.3s ease both;">
          <div style="display:flex;align-items:center;gap:10px;margin-bottom:16px">
            <span style="font-size:1.6rem">{sec['emoji']}</span>
            <div>
              <div style="font-size:0.85rem;font-weight:700;color:{TEXT}">{sec['title']}</div>
              <div style="font-size:0.65rem;color:{TEXT2}">{sec['subtitle']}</div>
            </div>
          </div>
        """, unsafe_allow_html=True)

        # --- SOLUTIONS ------------------------------------
        if sec["key"] == "solutions":
            sol = SOLUTIONS.get(level, SOLUTIONS["MILD"])
            tab1, tab2, tab3 = st.tabs(["&#9889; Immediate", "&#128197; Today", "&#128467; This Week"])
            for tab, tips_key, icon in [(tab1, "immediate", "&#9889;"), (tab2, "today", "&#128197;"), (tab3, "this_week", "&#128467;")]:
                with tab:
                    for tip in sol[tips_key]:
                        st.markdown(f"""
                        <div style="display:flex;align-items:flex-start;gap:10px;padding:10px 12px;
                             background:{EFFECT_BG};border-radius:10px;margin-bottom:6px;
                             border-left:3px solid {color};animation:fadeUp 0.3s ease both">
                          <span style="color:{color};font-weight:700;flex-shrink:0">v</span>
                          <div style="font-size:0.85rem;color:{TEXT};line-height:1.5">{tip}</div>
                        </div>
                        """, unsafe_allow_html=True)

        # --- BREATHING ------------------------------------
        elif sec["key"] == "breathing":
            tech = BREATHING_TECHNIQUES.get(level, BREATHING_TECHNIQUES["MILD"])
            inhale = tech["inhale"]; hold = tech["hold"]
            exhale = tech["exhale"]; hold2 = tech["hold2"]; rounds = tech["rounds"]

            breath_html = f"""
<!DOCTYPE html><html><head>
<style>
  *{{margin:0;padding:0;box-sizing:border-box}}
  body{{background:transparent;font-family:'Sora',sans-serif;display:flex;flex-direction:column;align-items:center;padding:16px 0}}
  .ring{{position:relative;width:160px;height:160px;margin:0 auto 16px}}
  .circle{{width:100%;height:100%;border-radius:50%;background:{'rgba(110,231,247,0.08)' if dark else 'rgba(110,231,247,0.15)'};
    border:3px solid {color};display:flex;align-items:center;justify-content:center;
    transition:transform 0.5s ease,opacity 0.5s ease;}}
  .inst{{font-size:1rem;font-weight:700;color:{color};text-align:center;}}
  .secs{{font-size:0.72rem;color:{TEXT2};margin-top:4px;}}
  .round{{font-size:0.72rem;color:{TEXT2};text-align:center;margin-top:8px;}}
  .btn{{background:{'rgba(110,231,247,0.1)' if dark else 'rgba(110,231,247,0.15)'};border:1.5px solid {color};
    border-radius:999px;padding:8px 24px;font-size:0.78rem;font-weight:600;
    color:{color};cursor:pointer;margin-top:12px;font-family:'Sora',sans-serif;}}
  .btn:hover{{background:{'rgba(110,231,247,0.2)' if dark else 'rgba(110,231,247,0.25)'}}}
  .tech{{font-size:0.68rem;color:{TEXT2};text-align:center;margin-bottom:12px;text-transform:uppercase;letter-spacing:0.1em}}
</style></head><body>
<div class="tech">{tech['name']}</div>
<div class="ring">
  <div class="circle" id="circle">
    <div>
      <div class="inst" id="inst">Ready</div>
      <div class="secs" id="secs">Press Start</div>
    </div>
  </div>
</div>
<div class="round" id="round">Round 0 / {rounds}</div>
<button class="btn" id="btn" onclick="toggle()">&#9654; Start</button>
<script>
const INHALE={inhale}, HOLD={hold}, EXHALE={exhale}, HOLD2={hold2}, ROUNDS={rounds};
let running=false, round=0, timer=null;
const circle=document.getElementById('circle');
const inst=document.getElementById('inst');
const secs=document.getElementById('secs');
const roundEl=document.getElementById('round');
const btn=document.getElementById('btn');

function phase(name, duration, scale, next) {{
  if(!running) return;
  inst.textContent = name;
  circle.style.transform = `scale(${{scale}})`;
  let t = duration;
  secs.textContent = t + 's';
  clearInterval(timer);
  timer = setInterval(() => {{
    t--;
    secs.textContent = t + 's';
    if(t <= 0) {{ clearInterval(timer); next(); }}
  }}, 1000);
}}

function runRound() {{
  if(!running) return;
  round++;
  roundEl.textContent = `Round ${{round}} / {rounds}`;
  phase('Inhale &#127788;', INHALE, 1.25, () => {{
    if(HOLD > 0) phase('Hold &#129296;', HOLD, 1.25, () => exhalePhase());
    else exhalePhase();
  }});
}}
function exhalePhase() {{
  phase('Exhale &#128558;‍&#128168;', EXHALE, 0.85, () => {{
    if(HOLD2 > 0) phase('Hold &#129296;', HOLD2, 0.85, () => nextRound());
    else nextRound();
  }});
}}
function nextRound() {{
  if(round >= ROUNDS) {{ done(); return; }}
  runRound();
}}
function done() {{
  running=false;
  inst.textContent = '&#10003; Done!';
  secs.textContent = 'Great job!';
  circle.style.transform = 'scale(1)';
  btn.textContent = '&#9654; Restart';
  round = 0;
  roundEl.textContent = `Round 0 / {rounds}`;
}}
function toggle() {{
  if(running) {{ running=false; clearInterval(timer); btn.textContent='&#9654; Start'; inst.textContent='Paused'; secs.textContent=''; circle.style.transform='scale(1)'; }}
  else {{ running=true; btn.textContent='&#9208; Pause'; if(round>=ROUNDS) round=0; runRound(); }}
}}
</script></body></html>"""
            components.html(breath_html, height=300, scrolling=False)

        # --- COMEDY ---------------------------------------
        elif sec["key"] == "comedy":
            cats = list(COMEDY_CATEGORIES.keys())
            cat_cols = st.columns(3)
            for ci, cat in enumerate(cats):
                with cat_cols[ci % 3]:
                    is_cat_open = cat in st.session_state.get("sol_comedy_open", set())
                    cat_bg  = f"{'rgba(110,231,247,0.1)' if dark else 'rgba(110,231,247,0.12)'}" if is_cat_open else EFFECT_BG
                    cat_bdr = f"2px solid {CYAN}" if is_cat_open else f"1px solid {BORDER}"
                    st.markdown(f"""
                    <div style="background:{cat_bg};border:{cat_bdr};border-radius:12px;
                         padding:12px 8px;text-align:center;margin-bottom:6px;">
                      <div style="font-size:1.4rem">{cat.split()[0]}</div>
                      <div style="font-size:0.65rem;font-weight:600;color:{CYAN if is_cat_open else TEXT};margin-top:3px">{' '.join(cat.split()[1:])}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    if st.button("Open" if not is_cat_open else "Close", key=f"cat_toggle_{cat}"):
                        if "sol_comedy_open" not in st.session_state:
                            st.session_state.sol_comedy_open = set()
                        if is_cat_open:
                            st.session_state.sol_comedy_open.discard(cat)
                        else:
                            st.session_state.sol_comedy_open.add(cat)
                        st.rerun()

            # Show open comedy categories
            for cat in cats:
                if cat not in st.session_state.get("sol_comedy_open", set()):
                    continue
                st.markdown(f"""
                <div style="background:{EFFECT_BG};border:1px solid {BORDER};
                     border-radius:12px;padding:14px 16px;margin-bottom:8px;
                     animation:slideDown 0.25s ease both;">
                  <div style="font-size:0.65rem;text-transform:uppercase;letter-spacing:0.1em;
                       font-weight:700;color:{CYAN};margin-bottom:10px">{cat}</div>
                """, unsafe_allow_html=True)
                cache_key = f"{cat}_{level}"
                if cache_key in st.session_state.sol_comedy:
                    st.markdown(f"""
                    <div style="font-size:0.88rem;line-height:1.85;color:{TEXT};
                         white-space:pre-wrap">{st.session_state.sol_comedy[cache_key]}</div>
                    """, unsafe_allow_html=True)
                else:
                    if st.button(f"&#10024; Generate {cat}", key=f"gen_{cat}"):
                        with st.spinner("VoxAI generating Tamil content..."):
                            content = _generate_comedy(api_key, cat, level)
                            st.session_state.sol_comedy[cache_key] = content
                            st.rerun()
                if cache_key in st.session_state.sol_comedy:
                    if st.button("&#128260; Generate New", key=f"regen_{cat}"):
                        with st.spinner("Generating fresh content..."):
                            content = _generate_comedy(api_key, cat, level)
                            st.session_state.sol_comedy[cache_key] = content
                            st.rerun()
                st.markdown('</div>', unsafe_allow_html=True)

        # --- SONGS ----------------------------------------
        elif sec["key"] == "songs":
            pl = YOUTUBE_PLAYLISTS.get(level, YOUTUBE_PLAYLISTS["MILD"])
            st.markdown(f"""
            <div style="margin-bottom:14px">
              <div style="font-size:0.72rem;font-weight:600;color:{TEXT2};margin-bottom:8px">&#127916; YouTube Playlist</div>
              <a href="{pl['url']}" target="_blank"
                 style="display:flex;align-items:center;gap:10px;padding:12px 16px;
                        background:{EFFECT_BG};border:1px solid {BORDER};border-radius:12px;
                        text-decoration:none;color:{TEXT};transition:all 0.2s;">
                <span style="font-size:1.4rem">&#9654;</span>
                <div>
                  <div style="font-size:0.82rem;font-weight:600">{pl['label']}</div>
                  <div style="font-size:0.68rem;color:{TEXT2};margin-top:2px">Opens in YouTube &rarr;</div>
                </div>
              </a>
            </div>
            """, unsafe_allow_html=True)

            # BGM player
            cfg   = BGM_CONFIGS.get(level, BGM_CONFIGS["MILD"])
            bgm_html = f"""
<!DOCTYPE html><html><head>
<style>
  *{{margin:0;padding:0;box-sizing:border-box}}body{{background:transparent;font-family:'Sora',sans-serif;padding:4px 0}}
  .player{{background:{'rgba(22,28,52,0.8)' if dark else '#e8edf8'};border:1px solid {'rgba(255,255,255,0.08)' if dark else 'rgba(92,107,192,0.2)'};border-radius:12px;padding:12px 16px;display:flex;align-items:center;gap:12px}}
  .viz{{display:flex;align-items:flex-end;gap:3px;height:28px}}
  .bar{{width:5px;border-radius:3px 3px 0 0;background:{color};opacity:0.8;height:4px;transition:height 0.1s ease}}
  .info{{flex:1}}.lbl{{font-size:0.72rem;font-weight:700;color:{color}}}.sub{{font-size:0.62rem;color:{'#7b80a0' if dark else '#6b7199'};margin-top:2px}}
  .btns{{display:flex;gap:6px}}.btn{{border:none;border-radius:8px;cursor:pointer;font-size:0.7rem;font-weight:700;padding:5px 10px;transition:all 0.2s;font-family:'Sora',sans-serif}}
  .pbtn{{background:linear-gradient(135deg,{color},{color}bb);color:#080c14}}.sbtn{{background:{'rgba(255,255,255,0.08)' if dark else 'rgba(92,107,192,0.1)'};color:{'#7b80a0' if dark else '#6b7199'};border:1px solid {'rgba(255,255,255,0.1)' if dark else 'rgba(92,107,192,0.2)'}}}
</style></head><body>
<div class="player">
  <div class="viz" id="viz">{''.join(f'<div class="bar" id="b{i}"></div>' for i in range(10))}</div>
  <div class="info"><div class="lbl">&#127925; Mood BGM - {level.title()}</div><div class="sub">Background melody looping</div></div>
  <div class="btns"><button class="btn pbtn" id="pb" onclick="toggle()">&#9208;</button><button class="btn sbtn" onclick="stopBgm()">&#9209;</button></div>
</div>
<script>
const NOTES={cfg['notes']};const DURS={cfg['durs']};const VOL={cfg['vol']};const WTYPE='{cfg['type']}';
let ctx=null,playing=false,idx=0,bgmTimer=null,animTimer=null;
const bars=Array.from({{length:10}},(_,i)=>document.getElementById('b'+i));
function start(){{ctx=new(window.AudioContext||window.webkitAudioContext)();playing=true;schedule();anim();}}
function schedule(){{if(!playing)return;const i=idx%NOTES.length,f=NOTES[i],d=DURS[i];idx++;const o=ctx.createOscillator(),g=ctx.createGain();o.connect(g);g.connect(ctx.destination);o.type=WTYPE;o.frequency.setValueAtTime(f,ctx.currentTime);g.gain.setValueAtTime(0,ctx.currentTime);g.gain.linearRampToValueAtTime(VOL,ctx.currentTime+0.06);g.gain.exponentialRampToValueAtTime(0.001,ctx.currentTime+d*0.88);o.start(ctx.currentTime);o.stop(ctx.currentTime+d);bgmTimer=setTimeout(schedule,d*1000);}}
function anim(){{if(!playing){{bars.forEach(b=>b.style.height='4px');return;}}bars.forEach(b=>b.style.height=(Math.random()*20+4)+'px');animTimer=setTimeout(anim,120);}}
function toggle(){{const btn=document.getElementById('pb');if(playing){{playing=false;clearTimeout(bgmTimer);clearTimeout(animTimer);bars.forEach(b=>b.style.height='4px');if(ctx)ctx.suspend();btn.textContent='&#9654;';}}else{{playing=true;if(ctx)ctx.resume();else start();schedule();anim();btn.textContent='&#9208;';}}}}
function stopBgm(){{playing=false;clearTimeout(bgmTimer);clearTimeout(animTimer);bars.forEach(b=>b.style.height='4px');if(ctx){{ctx.close();ctx=null;idx=0;}}document.getElementById('pb').textContent='&#9654;';}}
window.addEventListener('load',()=>setTimeout(start,600));
</script></body></html>"""
            components.html(bgm_html, height=62, scrolling=False)

            # Gemini TTS song
            st.markdown(f'<div style="font-size:0.72rem;font-weight:600;color:{TEXT2};margin:12px 0 8px">&#127908; VoxAI Tamil Song</div>', unsafe_allow_html=True)
            if st.session_state.sol_song:
                st.audio(st.session_state.sol_song, format="audio/wav", autoplay=False)
            if st.button("&#127925; Generate Tamil Song", key="gen_song"):
                with st.spinner("VoxAI composing & singing..."):
                    song = _generate_tts_song(api_key, level)
                    if song:
                        st.session_state.sol_song = song
                        st.rerun()
                    else:
                        st.warning("Song generation failed. Try again.")

        # --- GAME -----------------------------------------
        elif sec["key"] == "game":
            game = GAMES.get(level, "bubble_pop")
            _render_game(game, level, color, dark, TEXT, TEXT2, EFFECT_BG, BORDER)

        # --- AFFIRMATIONS ---------------------------------
        elif sec["key"] == "affirmations":
            idx_q = st.session_state.sol_quote_idx % len(QUOTES)
            q     = QUOTES[idx_q]
            st.markdown(f"""
            <div style="text-align:center;padding:20px;background:{EFFECT_BG};
                 border-radius:14px;border:1.5px solid {BORDER};margin-bottom:10px">
              <div style="font-size:1.5rem;margin-bottom:10px">&#10024;</div>
              <div style="font-family:'Fraunces',serif;font-size:1.05rem;font-weight:700;
                   color:{TEXT};line-height:1.6;margin-bottom:8px">"{q['en']}"</div>
              <div style="font-size:0.88rem;color:{TEXT2};line-height:1.6;
                   font-style:italic">"{q['ta']}"</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("&#10024; New Quote", key="new_quote"):
                st.session_state.sol_quote_idx = random.randint(0, len(QUOTES) - 1)
                st.rerun()

        # --- HELPLINE -------------------------------------
        elif sec["key"] == "helpline":
            helplines = [
                {"name": "iCall",                 "num": "9152987821",    "note": "Mon-Sat, 8AM-10PM"},
                {"name": "Vandrevala Foundation", "num": "1860-2662-345", "note": "24/7, Free"},
                {"name": "Snehi",                 "num": "044-24640050",  "note": "Mon-Sat, 8AM-10PM"},
            ]
            st.markdown(f"""
            <div style="background:rgba(255,92,122,0.08);border:1px solid rgba(255,92,122,0.25);
                 border-radius:12px;padding:12px 16px;margin-bottom:10px;font-size:0.82rem;color:{TEXT}">
              ❤ You are not alone. Reaching out is a sign of strength.
            </div>
            """, unsafe_allow_html=True)
            for h in helplines:
                st.markdown(f"""
                <div style="display:flex;justify-content:space-between;align-items:center;
                     padding:12px 16px;background:{EFFECT_BG};border-radius:10px;
                     margin-bottom:6px;border:1px solid {BORDER}">
                  <div>
                    <div style="font-size:0.82rem;font-weight:600;color:{TEXT}">{h['name']}</div>
                    <div style="font-size:0.68rem;color:{TEXT2};margin-top:2px">{h['note']}</div>
                  </div>
                  <div style="font-size:0.9rem;font-weight:700;color:{RED}">&#128222; {h['num']}</div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    # -- Start over ----------------------------------------
    st.markdown('<div style="height:12px"></div>', unsafe_allow_html=True)
    if st.button("&#128260;  Start Over", use_container_width=True, key="start_over"):
        return "restart"

    return None


def _render_game(game, level, color, dark, TEXT, TEXT2, EFFECT_BG, BORDER):
    """Render the appropriate stress relief game."""

    if game == "bubble_pop":
        game_html = f"""
<!DOCTYPE html><html><head>
<style>*{{margin:0;padding:0;box-sizing:border-box}}body{{background:transparent;font-family:'Sora',sans-serif;text-align:center;padding:8px 0}}
canvas{{border-radius:14px;background:{'rgba(22,28,52,0.5)' if dark else '#e8edf8'};cursor:pointer}}
.score{{font-size:0.82rem;color:{TEXT2};margin-bottom:8px}}.title{{font-size:0.78rem;font-weight:700;color:{color};margin-bottom:6px}}</style></head><body>
<div class="title">&#129767; Bubble Pop - Pop them all!</div>
<div class="score">Score: <span id="sc">0</span></div>
<canvas id="c" width="340" height="200"></canvas>
<script>
const cv=document.getElementById('c'),ctx=cv.getContext('2d');
let score=0,bubbles=[];
function mkBubble(){{return{{x:Math.random()*300+20,y:Math.random()*160+20,r:Math.random()*20+10,c:`hsl(${{Math.random()*360}},70%,60%)`,alive:true}};}}
for(let i=0;i<12;i++)bubbles.push(mkBubble());
function draw(){{ctx.clearRect(0,0,340,200);bubbles.forEach(b=>{{if(!b.alive)return;ctx.beginPath();ctx.arc(b.x,b.y,b.r,0,Math.PI*2);ctx.fillStyle=b.c+'88';ctx.fill();ctx.strokeStyle=b.c;ctx.lineWidth=2;ctx.stroke();}});requestAnimationFrame(draw);}}
cv.onclick=e=>{{const r=cv.getBoundingClientRect(),mx=e.clientX-r.left,my=e.clientY-r.top;bubbles.forEach((b,i)=>{{if(!b.alive)return;const d=Math.hypot(mx-b.x,my-b.y);if(d<b.r){{b.alive=false;score++;document.getElementById('sc').textContent=score;setTimeout(()=>{{bubbles[i]=mkBubble();}},800);}}}}); }};
draw();
</script></body></html>"""
        components.html(game_html, height=260, scrolling=False)

    elif game == "breathing_ball":
        game_html = f"""
<!DOCTYPE html><html><head>
<style>*{{margin:0;padding:0;box-sizing:border-box}}body{{background:transparent;font-family:'Sora',sans-serif;text-align:center;padding:8px 0}}
.title{{font-size:0.78rem;font-weight:700;color:{color};margin-bottom:8px}}
.inst{{font-size:0.9rem;color:{color};font-weight:700;margin:8px 0 4px}}
.sub{{font-size:0.7rem;color:{TEXT2}}}</style></head><body>
<div class="title">&#129729; Breathing Ball - Follow the ball</div>
<canvas id="c" width="200" height="200"></canvas>
<div class="inst" id="inst">Inhale...</div>
<div class="sub" id="sub">Expand with the ball</div>
<script>
const cv=document.getElementById('c'),ctx=cv.getContext('2d');
let r=30,growing=true,phase='inhale';
function draw(){{ctx.clearRect(0,0,200,200);const grad=ctx.createRadialGradient(100,100,0,100,100,r);grad.addColorStop(0,'{color}44');grad.addColorStop(1,'{color}11');ctx.beginPath();ctx.arc(100,100,r,0,Math.PI*2);ctx.fillStyle=grad;ctx.fill();ctx.strokeStyle='{color}';ctx.lineWidth=3;ctx.stroke();
if(growing){{r+=0.4;if(r>=75){{growing=false;phase='exhale';document.getElementById('inst').textContent='Exhale...';document.getElementById('sub').textContent='Shrink with the ball';}}}}
else{{r-=0.4;if(r<=30){{growing=true;phase='inhale';document.getElementById('inst').textContent='Inhale...';document.getElementById('sub').textContent='Expand with the ball';}}}}
requestAnimationFrame(draw);}}draw();
</script></body></html>"""
        components.html(game_html, height=290, scrolling=False)

    elif game == "tap_destroy":
        game_html = f"""
<!DOCTYPE html><html><head>
<style>*{{margin:0;padding:0;box-sizing:border-box}}body{{background:transparent;font-family:'Sora',sans-serif;text-align:center;padding:8px 0}}
canvas{{border-radius:14px;background:{'rgba(22,28,52,0.5)' if dark else '#e8edf8'};cursor:crosshair}}
.title{{font-size:0.78rem;font-weight:700;color:{color};margin-bottom:6px}}
.score{{font-size:0.82rem;color:{TEXT2};margin-bottom:6px}}</style></head><body>
<div class="title">&#128165; Tap to Destroy - Release your stress!</div>
<div class="score">Destroyed: <span id="sc">0</span></div>
<canvas id="c" width="340" height="200"></canvas>
<script>
const cv=document.getElementById('c'),ctx=cv.getContext('2d');
let score=0,blocks=[],particles=[];
function mkBlock(){{return{{x:Math.random()*290+25,y:Math.random()*150+25,w:40+Math.random()*30,h:20+Math.random()*20,c:`hsl(${{Math.random()*30+0}},80%,55%)`,alive:true}};}}
for(let i=0;i<8;i++)blocks.push(mkBlock());
function mkParticles(x,y,c){{for(let i=0;i<8;i++)particles.push({{x,y,vx:(Math.random()-0.5)*6,vy:(Math.random()-0.5)*6,life:1,c}});}}
function draw(){{ctx.clearRect(0,0,340,200);
blocks.forEach(b=>{{if(!b.alive)return;ctx.fillStyle=b.c;ctx.beginPath();ctx.roundRect(b.x-b.w/2,b.y-b.h/2,b.w,b.h,6);ctx.fill();}});
particles.forEach((p,i)=>{{p.x+=p.vx;p.y+=p.vy;p.life-=0.05;ctx.globalAlpha=p.life;ctx.fillStyle=p.c;ctx.beginPath();ctx.arc(p.x,p.y,4,0,Math.PI*2);ctx.fill();ctx.globalAlpha=1;}});
particles=particles.filter(p=>p.life>0);
requestAnimationFrame(draw);}}
cv.onclick=e=>{{const r=cv.getBoundingClientRect(),mx=e.clientX-r.left,my=e.clientY-r.top;
blocks.forEach((b,i)=>{{if(!b.alive)return;if(mx>b.x-b.w/2&&mx<b.x+b.w/2&&my>b.y-b.h/2&&my<b.y+b.h/2){{b.alive=false;mkParticles(b.x,b.y,b.c);score++;document.getElementById('sc').textContent=score;setTimeout(()=>blocks[i]=mkBlock(),1000);}}}});}};
draw();
</script></body></html>"""
        components.html(game_html, height=270, scrolling=False)

    else:  # color_sort default
        game_html = f"""
<!DOCTYPE html><html><head>
<style>*{{margin:0;padding:0;box-sizing:border-box}}body{{background:transparent;font-family:'Sora',sans-serif;text-align:center;padding:8px 0}}
.title{{font-size:0.78rem;font-weight:700;color:{color};margin-bottom:6px}}
.info{{font-size:0.72rem;color:{TEXT2};margin-bottom:10px}}
.grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;max-width:280px;margin:0 auto}}
.cell{{height:52px;border-radius:10px;cursor:pointer;border:2px solid transparent;transition:all 0.2s}}
.cell:hover{{transform:scale(1.05);border-color:rgba(255,255,255,0.3)}}</style></head><body>
<div class="title">&#127912; Color Match - Tap matching pairs!</div>
<div class="info">Score: <span id="sc">0</span> | Pairs: <span id="pr">0</span>/4</div>
<div class="grid" id="grid"></div>
<script>
const colors=['#ff6b9d','#6ee7f7','#ffd97d','#69f0ae','#ff6b9d','#6ee7f7','#ffd97d','#69f0ae'];
let cards=[...colors].sort(()=>Math.random()-0.5).map((c,i)=>{{return{{id:i,color:c,matched:false,selected:false}};}});
let selected=[],score=0,pairs=0;
function render(){{const grid=document.getElementById('grid');grid.innerHTML='';
cards.forEach((c,i)=>{{const div=document.createElement('div');div.className='cell';
div.style.background=c.matched?c.color:c.selected?c.color:'{'rgba(28,32,52,0.6)' if dark else '#d0d8f0'}';
div.style.borderColor=c.selected?'white':'transparent';
div.onclick=()=>pick(i);grid.appendChild(div);}});}}
function pick(i){{const c=cards[i];if(c.matched||c.selected||selected.length>=2)return;c.selected=true;selected.push(i);render();
if(selected.length==2){{setTimeout(()=>{{const [a,b]=selected;if(cards[a].color===cards[b].color){{cards[a].matched=cards[b].matched=true;pairs++;score+=10;document.getElementById('pr').textContent=pairs;document.getElementById('sc').textContent=score;if(pairs==4)setTimeout(()=>{{cards=[...colors].sort(()=>Math.random()-0.5).map((c,i)=>{{return{{id:i,color:c,matched:false,selected:false}}}});selected=[];pairs=0;render();}},800);}}else{{cards[a].selected=cards[b].selected=false;}}selected=[];render();}},600);}}}}
</script></body></html>"""
        components.html(game_html, height=240, scrolling=False)