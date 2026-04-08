# -*- coding: utf-8 -*-
"""
Stress Detector - question_page.py
Animated question UI with batch loading (5+5+4)
Answer types: Choose / Type / Voice / Skip
"""

import streamlit as st
import streamlit.components.v1 as components
import random
from questions import QUESTIONS, QUESTION_BATCHES, BATCH_LABELS


def init_question_state():
    """Initialize all question-related session state."""
    defaults = {
        "q_answers":        {},       # {question_id: "A"/"B"/"C"/"D"/"skip"/typed_text}
        "q_answer_types":   {},       # {question_id: "choose"/"type"/"voice"/"skip"}
        "q_current_idx":    0,        # index within current batch
        "q_batch_idx":      0,        # 0=Q1-5, 1=Q6-10, 2=Q11-14
        "q_show_more":      False,    # show "5 more questions?" prompt
        "q_done":           False,    # user clicked Done & Analyze
        "q_voice_bytes":    {},       # {question_id: audio_bytes}
        "q_slide_dir":      "right",  # animation direction
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def render_question_page(dark, TEXT, TEXT2, CYAN, GREEN, RED, YELLOW, PURPLE, CARD_BG, BORDER, EFFECT_BG, BG):
    """
    Renders the full question page UI.
    Returns "done" if user wants to analyze, else None.
    """
    init_question_state()

    batch_idx   = st.session_state.q_batch_idx
    current_idx = st.session_state.q_current_idx
    batch       = QUESTION_BATCHES[batch_idx]
    total_done  = batch_idx * 5 + current_idx
    total_qs    = 14

    # -- Progress & mood emoji ----------------------------
    answered_count = len([v for v in st.session_state.q_answers.values() if v != "skip"])
    skipped_count  = len([v for v in st.session_state.q_answers.values() if v == "skip"])

    # Mood emoji based on answered score so far
    score_so_far = sum(
        QUESTIONS[i]["options"].get(st.session_state.q_answers.get(QUESTIONS[i]["id"], ""), {}).get("score", 0)
        for i in range(total_done)
        if st.session_state.q_answers.get(QUESTIONS[i]["id"], "skip") != "skip"
        and st.session_state.q_answers.get(QUESTIONS[i]["id"], "") in QUESTIONS[i]["options"]
    )
    mood_emoji = "&#128522;" if score_so_far <= 3 else ("&#128528;" if score_so_far <= 7 else ("&#128533;" if score_so_far <= 12 else "&#128543;"))

    # Compute bg color shift
    stress_pct = min(100, (score_so_far / max(1, total_done * 3)) * 100)
    if stress_pct < 33:
        glow_color = "rgba(105,240,174,0.08)"
    elif stress_pct < 66:
        glow_color = "rgba(255,217,125,0.08)"
    else:
        glow_color = "rgba(255,92,122,0.08)"

    # -- Header -------------------------------------------
    st.markdown(f"""
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px">
      <div>
        <div style="font-size:0.65rem;text-transform:uppercase;letter-spacing:0.14em;font-weight:700;color:{TEXT2}">
          {BATCH_LABELS[batch_idx]}
        </div>
        <div style="font-size:0.78rem;color:{TEXT2};margin-top:2px">
          {answered_count} answered  -  {skipped_count} skipped
        </div>
      </div>
      <div style="font-size:2rem">{mood_emoji}</div>
    </div>
    """, unsafe_allow_html=True)

    # Progress bar
    prog_pct = (total_done / total_qs) * 100
    st.markdown(f"""
    <div style="margin-bottom:20px">
      <div style="display:flex;justify-content:space-between;font-size:0.68rem;color:{TEXT2};margin-bottom:5px">
        <span>Question {total_done + 1} of {total_qs}</span>
        <span>{int(prog_pct)}% complete</span>
      </div>
      <div style="height:6px;background:{'rgba(255,255,255,0.07)' if dark else 'rgba(0,0,0,0.07)'};border-radius:99px;overflow:hidden">
        <div style="height:100%;width:{prog_pct}%;background:linear-gradient(90deg,{GREEN},{YELLOW},{RED});border-radius:99px;transition:width 0.5s ease"></div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # -- Batch mini progress dots --------------------------
    dots_html = '<div style="display:flex;gap:6px;margin-bottom:20px;justify-content:center">'
    for bi, batch in enumerate(QUESTION_BATCHES):
        for qi in range(len(batch)):
            global_i = bi * 5 + qi
            q        = QUESTIONS[global_i]
            qid      = q["id"]
            ans      = st.session_state.q_answers.get(qid)
            if ans and ans != "skip":
                dot_color = GREEN
            elif ans == "skip":
                dot_color = TEXT2
            elif global_i == total_done:
                dot_color = CYAN
            else:
                dot_color = "rgba(255,255,255,0.1)" if dark else "rgba(0,0,0,0.1)"
            size = "10px" if global_i == total_done else "7px"
            dots_html += f'<div style="width:{size};height:{size};border-radius:50%;background:{dot_color};transition:all 0.3s;{"box-shadow:0 0 6px "+CYAN if global_i==total_done else ""}"></div>'
    dots_html += '</div>'
    st.markdown(dots_html, unsafe_allow_html=True)

    # -- Current question card -----------------------------
    if current_idx < len(QUESTION_BATCHES[batch_idx]):
        q   = QUESTION_BATCHES[batch_idx][current_idx]
        qid = q["id"]

        st.markdown(f"""
        <div style="background:{glow_color};border:1.5px solid {'rgba(110,231,247,0.2)' if dark else 'rgba(92,107,192,0.15)'};
             border-radius:20px;padding:24px 22px;margin-bottom:16px;
             animation:slideIn 0.35s cubic-bezier(0.34,1.56,0.64,1) both;">
          <div style="font-size:2.2rem;margin-bottom:10px">{q['emoji']}</div>
          <div style="font-family:'Fraunces',serif;font-size:1.25rem;font-weight:700;
               color:{TEXT};line-height:1.4">{q['text']}</div>
        </div>
        <style>
        @keyframes slideIn{{
          from{{opacity:0;transform:translateX(40px) scale(0.97)}}
          to{{opacity:1;transform:translateX(0) scale(1)}}
        }}
        </style>
        """, unsafe_allow_html=True)

        # -- Answer type tabs -----------------------------
        tab_choose, tab_type, tab_voice = st.tabs(["&#128280;  Choose", "✏  Type", "&#127897;  Voice"])

        with tab_choose:
            st.markdown('<div style="height:8px"></div>', unsafe_allow_html=True)
            current_ans = st.session_state.q_answers.get(qid, "")
            for opt_key, opt_val in q["options"].items():
                is_sel  = current_ans == opt_key
                bg      = f"{'rgba(110,231,247,0.12)' if dark else 'rgba(110,231,247,0.15)'}" if is_sel else EFFECT_BG
                border  = f"2px solid {CYAN}" if is_sel else f"1px solid {BORDER}"
                glow    = f"box-shadow:0 0 0 2px {CYAN},0 4px 16px rgba(110,231,247,0.15);" if is_sel else ""
                st.markdown(f"""
                <div style="background:{bg};border:{border};border-radius:12px;
                     padding:12px 16px;margin-bottom:8px;cursor:pointer;
                     display:flex;align-items:center;gap:12px;{glow}transition:all 0.2s;
                     animation:fadeUp 0.3s ease both;">
                  <div style="width:28px;height:28px;border-radius:50%;
                       background:{'linear-gradient(135deg,'+CYAN+',#3ab8cc)' if is_sel else EFFECT_BG};
                       border:{'none' if is_sel else '1.5px solid '+BORDER};
                       display:flex;align-items:center;justify-content:center;
                       font-size:0.72rem;font-weight:800;
                       color:{'#080c14' if is_sel else TEXT2};flex-shrink:0">{opt_key}</div>
                  <div style="font-size:0.85rem;font-weight:{'600' if is_sel else '400'};
                       color:{''+CYAN if is_sel else TEXT}">{opt_val['text']}</div>
                  {'<div style="margin-left:auto;color:'+CYAN+';font-size:0.8rem">v</div>' if is_sel else ''}
                </div>
                """, unsafe_allow_html=True)
                if st.button(f"{opt_key}. {opt_val['text']}", key=f"opt_{qid}_{opt_key}"):
                    st.session_state.q_answers[qid]      = opt_key
                    st.session_state.q_answer_types[qid] = "choose"
                    # Auto advance
                    _advance_question(batch_idx, current_idx)
                    st.rerun()

        with tab_type:
            st.markdown('<div style="height:8px"></div>', unsafe_allow_html=True)
            st.markdown(f'<div style="font-size:0.78rem;color:{TEXT2};margin-bottom:8px">Type your answer - AI will interpret it</div>', unsafe_allow_html=True)
            typed = st.text_area(
                "type_ans", label_visibility="collapsed",
                placeholder="Write how you feel...",
                key=f"typed_{qid}",
                height=90,
            )
            if st.button("&#10003; Submit Answer", key=f"submit_type_{qid}"):
                if typed.strip():
                    st.session_state.q_answers[qid]      = f"TYPE:{typed.strip()}"
                    st.session_state.q_answer_types[qid] = "type"
                    _advance_question(batch_idx, current_idx)
                    st.rerun()
                else:
                    st.warning("Please write something before submitting.")

        with tab_voice:
            st.markdown('<div style="height:8px"></div>', unsafe_allow_html=True)
            st.markdown(f'<div style="font-size:0.78rem;color:{TEXT2};margin-bottom:8px">Record your answer - AI will transcribe & score it</div>', unsafe_allow_html=True)
            try:
                from audio_recorder_streamlit import audio_recorder
                recorded = audio_recorder(
                    text="", recording_color=CYAN, neutral_color="#6b7199",
                    icon_name="microphone", icon_size="2x",
                    pause_threshold=2.0, sample_rate=22050,
                    key=f"voice_q_{qid}",
                )
                if recorded:
                    st.session_state.q_voice_bytes[qid]  = recorded
                    st.session_state.q_answers[qid]      = "VOICE"
                    st.session_state.q_answer_types[qid] = "voice"
                    st.success("&#10003; Voice recorded!")
                    if st.button("Next &rarr;", key=f"voice_next_{qid}"):
                        _advance_question(batch_idx, current_idx)
                        st.rerun()
            except ImportError:
                st.warning("pip install audio-recorder-streamlit")

        # -- Skip + navigation -----------------------------
        st.markdown('<div style="height:8px"></div>', unsafe_allow_html=True)
        col_skip, col_back, col_next = st.columns([2, 1, 1])
        with col_skip:
            if st.button("Skip this question &rarr;", key=f"skip_{qid}"):
                st.session_state.q_answers[qid]      = "skip"
                st.session_state.q_answer_types[qid] = "skip"
                _advance_question(batch_idx, current_idx)
                st.rerun()
        with col_back:
            if total_done > 0:
                if st.button("&larr; Back", key=f"back_{qid}"):
                    _go_back(batch_idx, current_idx)
                    st.rerun()
        with col_next:
            if st.session_state.q_answers.get(qid):
                if st.button("Next &rarr;", key=f"next_{qid}"):
                    _advance_question(batch_idx, current_idx)
                    st.rerun()

    # -- End of batch - show "5 more?" prompt -------------
    else:
        _render_batch_end(batch_idx, dark, TEXT, TEXT2, CYAN, GREEN, YELLOW, RED, EFFECT_BG, BORDER)

    # -- Always visible - Done & Analyze button ------------
    st.markdown('<div style="height:12px"></div>', unsafe_allow_html=True)
    if len(st.session_state.q_answers) > 0:
        answered = len([v for v in st.session_state.q_answers.values() if v != "skip"])
        if st.button(f"&#10003;  Done & Analyze  ({answered} answered)", use_container_width=True, key="q_done_btn"):
            st.session_state.q_done = True
            return "done"

    return None


def _advance_question(batch_idx, current_idx):
    """Move to next question in batch."""
    batch = QUESTION_BATCHES[batch_idx]
    if current_idx + 1 < len(batch):
        st.session_state.q_current_idx = current_idx + 1
    else:
        # End of batch
        st.session_state.q_current_idx = len(batch)  # triggers batch end UI


def _go_back(batch_idx, current_idx):
    """Go to previous question."""
    if current_idx > 0:
        st.session_state.q_current_idx = current_idx - 1
    elif batch_idx > 0:
        st.session_state.q_batch_idx   = batch_idx - 1
        st.session_state.q_current_idx = len(QUESTION_BATCHES[batch_idx - 1]) - 1


def _render_batch_end(batch_idx, dark, TEXT, TEXT2, CYAN, GREEN, YELLOW, RED, EFFECT_BG, BORDER):
    """Show end-of-batch options."""
    answered = len([v for v in st.session_state.q_answers.values() if v != "skip"])

    if batch_idx < len(QUESTION_BATCHES) - 1:
        next_batch_size = len(QUESTION_BATCHES[batch_idx + 1])
        next_label      = BATCH_LABELS[batch_idx + 1]

        st.markdown(f"""
        <div style="text-align:center;padding:28px 20px;
             background:{'rgba(110,231,247,0.06)' if dark else 'rgba(110,231,247,0.1)'};
             border:1.5px solid rgba(110,231,247,0.25);border-radius:20px;
             animation:fadeUp 0.4s ease both;">
          <div style="font-size:2.5rem;margin-bottom:10px">&#10003;</div>
          <div style="font-family:'Fraunces',serif;font-size:1.3rem;font-weight:700;color:{TEXT}">
            Batch complete!
          </div>
          <div style="font-size:0.85rem;color:{TEXT2};margin-top:6px;margin-bottom:20px">
            {answered} questions answered so far.<br>
            Want to answer {next_batch_size} more? ({next_label})
          </div>
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            if st.button(f"➕  Yes, {next_batch_size} more questions", use_container_width=True, key=f"more_{batch_idx}"):
                st.session_state.q_batch_idx   = batch_idx + 1
                st.session_state.q_current_idx = 0
                st.rerun()
        with col2:
            if st.button("&#10003;  No, analyze now", use_container_width=True, key=f"analyze_now_{batch_idx}"):
                st.session_state.q_done = True
                st.rerun()

    else:
        # All 14 done
        st.markdown(f"""
        <div style="text-align:center;padding:28px 20px;
             background:{'rgba(105,240,174,0.08)' if dark else 'rgba(105,240,174,0.12)'};
             border:1.5px solid rgba(105,240,174,0.3);border-radius:20px;
             animation:fadeUp 0.4s ease both;">
          <div style="font-size:2.5rem;margin-bottom:10px">&#127881;</div>
          <div style="font-family:'Fraunces',serif;font-size:1.3rem;font-weight:700;color:{TEXT}">
            All questions done!
          </div>
          <div style="font-size:0.85rem;color:{TEXT2};margin-top:6px;margin-bottom:20px">
            {answered} out of 14 questions answered.<br>
            Ready to analyze your stress level.
          </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("&#10003;  Analyze Now", use_container_width=True, key="analyze_all_done"):
            st.session_state.q_done = True
            st.rerun()