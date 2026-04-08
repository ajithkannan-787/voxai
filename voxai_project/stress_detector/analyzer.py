# -*- coding: utf-8 -*-
"""
Stress Detector - analyzer.py
Voice + Questions combined analysis using Gemini
"""

import io
import json
import re
import librosa
import numpy as np
from questions import calculate_score, get_stress_level, QUESTIONS


def load_audio(file_bytes: bytes, filename: str = "audio.wav"):
    try:
        buf = io.BytesIO(file_bytes)
        y, sr = librosa.load(buf, sr=None, mono=True)
        return y, sr
    except Exception as e:
        raise ValueError(f"Could not load audio: {e}")


def extract_voice_features(y, sr) -> dict:
    try:
        f0, voiced, _ = librosa.pyin(
            y, fmin=librosa.note_to_hz('C2'), fmax=librosa.note_to_hz('C7')
        )
        voiced_f0  = f0[voiced & ~np.isnan(f0)] if f0 is not None else np.array([])
        pitch_mean = float(np.mean(voiced_f0)) if len(voiced_f0) > 0 else 0
        pitch_std  = float(np.std(voiced_f0))  if len(voiced_f0) > 0 else 0
        rms        = librosa.feature.rms(y=y)[0]
        threshold  = np.mean(rms) * 0.3
        speech_ratio = float(np.sum(rms > threshold) / len(rms)) if len(rms) > 0 else 0
        tempo, _   = librosa.beat.beat_track(y=y, sr=sr)
        return {
            "pitch_mean":   round(pitch_mean, 2),
            "pitch_std":    round(pitch_std, 2),
            "speech_ratio": round(speech_ratio, 2),
            "tempo":        round(float(tempo) if tempo else 0.0, 2),
            "energy":       round(float(np.mean(rms)), 5),
            "duration_sec": round(len(y) / sr, 1),
        }
    except Exception:
        return {
            "pitch_mean": 0, "pitch_std": 0,
            "speech_ratio": 0, "tempo": 0,
            "energy": 0, "duration_sec": round(len(y) / sr, 1) if sr > 0 else 0,
        }


def analyze_with_gemini(api_key, audio_bytes, mime_type, voice_features, answers, q_score_data):
    from google import genai
    from google.genai import types

    client = genai.Client(api_key=api_key, http_options={"api_version": "v1"})

    # Build question context
    q_context = ""
    if answers:
        q_context = "\n\nQUESTIONNAIRE ANSWERS:\n"
        for q in QUESTIONS:
            qid    = q["id"]
            answer = answers.get(qid)
            if not answer or answer == "skip":
                continue
            if answer.startswith("TYPE:"):
                q_context += f"  Q{qid}. {q['text']}\n  &rarr; (typed) {answer[5:]}\n"
            elif answer == "VOICE":
                q_context += f"  Q{qid}. {q['text']}\n  &rarr; (voice answered)\n"
            elif answer in q["options"]:
                opt_text = q["options"][answer]["text"]
                q_context += f"  Q{qid}. {q['text']}\n  &rarr; {answer}. {opt_text}\n"
        q_context += f"\n  Question Score: {q_score_data.get('raw_score', 0)} / {q_score_data.get('max_possible', 0)}"

    a_context = f"""
ACOUSTIC FEATURES:
  Pitch mean: {voice_features['pitch_mean']} Hz
  Pitch variation: {voice_features['pitch_std']} Hz
  Speech ratio: {voice_features['speech_ratio']}
  Energy: {voice_features['energy']}
  Duration: {voice_features['duration_sec']} seconds
"""

    prompt = f"""You are a compassionate mental wellness AI. Listen to this voice and analyze stress.

{a_context}
{q_context}

INSTRUCTIONS:
1. TRANSCRIBE exactly what was said (Tamil or English).
2. EMOTIONS: identify emotions (anxious, calm, tired, sad, happy, frustrated, neutral etc.)
3. TONE: flat, expressive, shaky, confident, monotone etc.
4. PACE: Fast / Normal / Slow / Irregular
5. STRESS MARKERS: pauses, hesitations, word choice, energy, breathing
6. VOICE STRESS SCORE: 0-15 based on voice + questionnaire
   0-4=LOW, 5-8=MILD, 9-12=MODERATE, 13-15=HIGH
7. STRESS REASONS: specific reasons why stressed or calm (2-3 sentences)
8. EMOTIONAL STATE: one phrase summary

Respond ONLY with valid JSON (no markdown):
{{
  "transcript": "<exact words>",
  "language_detected": "<Tamil|English|Mixed>",
  "emotions": ["<emotion1>", "<emotion2>"],
  "tone": "<tone description>",
  "pace": "<Fast|Normal|Slow|Irregular>",
  "stress_markers": "<what stood out>",
  "voice_stress_score": <0-15>,
  "stress_reasons": "<specific reasons>",
  "emotional_state": "<one phrase>",
  "gemini_reasoning": "<2-3 warm empathetic sentences>",
  "key_indicators": "<comma-separated key points>"
}}"""

    audio_part = types.Part.from_bytes(data=audio_bytes, mime_type=mime_type)
    response   = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[prompt, audio_part],
        config=types.GenerateContentConfig(temperature=0.0)
    )

    raw  = response.text.strip()
    raw  = re.sub(r"^```json\s*", "", raw)
    raw  = re.sub(r"\s*```$",     "", raw)
    return json.loads(raw.strip())


def combine_scores(voice_score: int, q_score_data: dict) -> int:
    if q_score_data["answered"] == 0:
        return voice_score
    raw    = q_score_data["raw_score"]
    max_p  = q_score_data["max_possible"]
    q_norm = round((raw / max_p) * 15) if max_p > 0 else 0
    return min(15, max(0, round(voice_score * 0.6 + q_norm * 0.4)))


def analyze(api_key, audio_bytes, filename="audio.wav", mime_type="audio/wav", answers=None):
    if answers is None:
        answers = {}

    y, sr          = load_audio(audio_bytes, filename)
    voice_features = extract_voice_features(y, sr)
    q_score_data   = calculate_score(answers)

    gemini_data    = analyze_with_gemini(
        api_key, audio_bytes, mime_type,
        voice_features, answers, q_score_data
    )

    voice_stress = int(gemini_data.get("voice_stress_score", 7))
    final_score  = combine_scores(voice_stress, q_score_data)
    stress_info  = get_stress_level(final_score)

    return {
        "transcript":       gemini_data.get("transcript", ""),
        "language":         gemini_data.get("language_detected", "Unknown"),
        "emotions":         gemini_data.get("emotions", []),
        "tone":             gemini_data.get("tone", ""),
        "pace":             gemini_data.get("pace", ""),
        "stress_markers":   gemini_data.get("stress_markers", ""),
        "stress_reasons":   gemini_data.get("stress_reasons", ""),
        "emotional_state":  gemini_data.get("emotional_state", ""),
        "gemini_reasoning": gemini_data.get("gemini_reasoning", ""),
        "key_indicators":   gemini_data.get("key_indicators", ""),
        "voice_score":      voice_stress,
        "q_score_data":     q_score_data,
        "final_score":      final_score,
        "stress_level":     stress_info["level"],
        "stress_label":     stress_info["label"],
        "stress_emoji":     stress_info["emoji"],
        "stress_color":     stress_info["color"],
        "stress_text_en":   stress_info["text_en"],
        "stress_text_ta":   stress_info["text_ta"],
        "voice_features":   voice_features,
        "method":           "voice + questions" if q_score_data["answered"] > 0 else "voice only",
    }