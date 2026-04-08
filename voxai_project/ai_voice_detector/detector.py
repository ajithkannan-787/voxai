# -*- coding: utf-8 -*-
"""
AI Voice Detector - detector.py
Analyzes audio to determine if voice is AI-generated or Human
"""

import numpy as np
import librosa
import io
import json
import re
from scipy import signal
from scipy.stats import kurtosis, skew


# -- LOAD AUDIO --------------------------------------------

def load_audio(file_bytes: bytes, filename: str = "audio.wav"):
    try:
        buf = io.BytesIO(file_bytes)
        y, sr = librosa.load(buf, sr=None, mono=True)
        return y, sr
    except Exception as e:
        raise ValueError(f"Could not load audio: {e}")


# -- LAYER 1: PITCH VARIATION ------------------------------

def analyze_pitch(y, sr) -> dict:
    """
    Real voices have natural pitch fluctuation.
    AI voices tend to be too smooth / perfectly consistent.
    """
    try:
        f0, voiced_flag, _ = librosa.pyin(
            y, fmin=librosa.note_to_hz('C2'),
            fmax=librosa.note_to_hz('C7')
        )
        voiced_f0 = f0[voiced_flag & ~np.isnan(f0)]

        if len(voiced_f0) < 10:
            return {"score": 50, "label": "Not enough voice", "detail": "Too short or silent"}

        variation = np.std(voiced_f0) / (np.mean(voiced_f0) + 1e-6)
        smoothness = np.mean(np.abs(np.diff(voiced_f0)))

        # High variation + some smoothness = human
        # Very low variation OR unnaturally perfect = AI
        if variation < 0.04:
            score = 85  # Very flat pitch &rarr; likely AI
            label = "Very flat pitch - AI pattern"
        elif variation < 0.08:
            score = 60
            label = "Slightly flat pitch - possibly AI"
        elif variation > 0.25:
            score = 30
            label = "High natural variation - Human pattern"
        else:
            score = 40
            label = "Normal pitch variation - likely Human"

        return {
            "score": score,
            "label": label,
            "detail": f"Pitch std/mean ratio: {variation:.3f}",
            "variation": float(variation),
        }
    except Exception as e:
        return {"score": 50, "label": "Analysis failed", "detail": str(e)}


# -- LAYER 2: RHYTHM CONSISTENCY ---------------------------

def analyze_rhythm(y, sr) -> dict:
    """
    AI voices have unnaturally consistent rhythm / timing.
    Human voices have natural micro-timing variations.
    """
    try:
        # RMS energy over frames
        rms = librosa.feature.rms(y=y, frame_length=2048, hop_length=512)[0]
        # Find speech segments (above threshold)
        threshold = np.mean(rms) * 0.3
        speech    = rms > threshold

        # Compute duration of each speech burst
        bursts = []
        in_burst = False
        count = 0
        for s in speech:
            if s:
                count += 1
                in_burst = True
            elif in_burst:
                bursts.append(count)
                count = 0
                in_burst = False

        if len(bursts) < 4:
            return {"score": 50, "label": "Not enough data", "detail": "Too short"}

        burst_std  = np.std(bursts)
        burst_mean = np.mean(bursts)
        cv = burst_std / (burst_mean + 1e-6)  # Coefficient of variation

        if cv < 0.15:
            score = 80
            label = "Unnaturally consistent rhythm - AI pattern"
        elif cv < 0.30:
            score = 60
            label = "Slightly consistent - possibly AI"
        elif cv > 0.55:
            score = 25
            label = "Natural rhythm variation - Human pattern"
        else:
            score = 40
            label = "Normal rhythm - likely Human"

        return {
            "score": score,
            "label": label,
            "detail": f"Rhythm variation (CV): {cv:.3f}",
            "cv": float(cv),
        }
    except Exception as e:
        return {"score": 50, "label": "Analysis failed", "detail": str(e)}


# -- LAYER 3: FREQUENCY SPECTRUM ---------------------------

def analyze_spectrum(y, sr) -> dict:
    """
    AI voices often have unnaturally clean spectra - missing
    the noise floor and subtle harmonic irregularities of real voices.
    """
    try:
        # Compute power spectrum
        freqs   = np.fft.rfftfreq(len(y), 1 / sr)
        power   = np.abs(np.fft.rfft(y)) ** 2
        power   = power / (np.sum(power) + 1e-12)

        # Spectral flatness - AI voices tend to be less flat (more tonal)
        spec_flatness = librosa.feature.spectral_flatness(y=y)[0]
        mean_flatness = np.mean(spec_flatness)

        # Spectral rolloff
        rolloff = librosa.feature.spectral_rolloff(y=y, sr=sr)[0]
        rolloff_std = np.std(rolloff)

        # High-freq noise floor - real voices have more noise
        hf_mask  = freqs > 8000
        hf_power = np.sum(power[hf_mask])

        if mean_flatness < 0.002 and hf_power < 0.001:
            score = 78
            label = "Too clean spectrum - AI pattern"
        elif mean_flatness < 0.005:
            score = 62
            label = "Slightly clean - possibly AI"
        elif mean_flatness > 0.015:
            score = 28
            label = "Natural noise floor - Human pattern"
        else:
            score = 42
            label = "Normal spectrum - likely Human"

        return {
            "score": score,
            "label": label,
            "detail": f"Spectral flatness: {mean_flatness:.4f}",
            "flatness": float(mean_flatness),
        }
    except Exception as e:
        return {"score": 50, "label": "Analysis failed", "detail": str(e)}


# -- LAYER 4: PAUSE PATTERNS -------------------------------

def analyze_pauses(y, sr) -> dict:
    """
    Real voices have natural micro-pauses and breath sounds.
    AI voices often have artificially clean silence between words.
    """
    try:
        rms       = librosa.feature.rms(y=y, frame_length=1024, hop_length=256)[0]
        threshold = np.mean(rms) * 0.15
        silences  = rms < threshold

        # Find silence durations
        silent_runs = []
        count = 0
        in_silence = False
        for s in silences:
            if s:
                count += 1
                in_silence = True
            elif in_silence:
                silent_runs.append(count)
                count = 0
                in_silence = False

        if len(silent_runs) < 3:
            return {"score": 50, "label": "Not enough pauses", "detail": "Very continuous speech"}

        pause_std  = np.std(silent_runs)
        pause_mean = np.mean(silent_runs)
        cv         = pause_std / (pause_mean + 1e-6)

        # Very uniform pauses = AI, irregular = human
        if cv < 0.2:
            score = 75
            label = "Too uniform pauses - AI pattern"
        elif cv < 0.4:
            score = 58
            label = "Slightly uniform - possibly AI"
        elif cv > 0.8:
            score = 25
            label = "Natural pause variation - Human pattern"
        else:
            score = 38
            label = "Normal pauses - likely Human"

        return {
            "score": score,
            "label": label,
            "detail": f"Pause variation (CV): {cv:.3f}",
            "cv": float(cv),
        }
    except Exception as e:
        return {"score": 50, "label": "Analysis failed", "detail": str(e)}


# -- LAYER 5: GEMINI ANALYSIS ------------------------------

def analyze_with_gemini(api_key: str, audio_bytes: bytes, mime_type: str = "audio/wav") -> dict:
    """
    Use Gemini to listen and reason about AI vs Human voice.
    """
    try:
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=api_key, http_options={"api_version": "v1"})

        prompt = """You are an expert audio forensics AI. Listen carefully to this voice recording.

Analyze these specific characteristics:
1. NATURALNESS: Does it sound naturally human with real breathing, micro-hesitations, emotional variation?
2. CONSISTENCY: Is the voice unnaturally consistent/perfect in tone, rhythm, and pronunciation?
3. ARTIFACTS: Are there any AI TTS artifacts - robotic tone, unnatural prosody, perfect diction?
4. BREATHING: Can you hear natural breath sounds between sentences?
5. EMOTION: Does the voice carry genuine emotional variation or is it flat/synthetic?

IMPORTANT: Even if the voice sounds natural and human-like, look for subtle TTS artifacts:
perfect breath control, no mouth sounds, no hesitations, robotic prosody patterns.
Modern TTS engines like ElevenLabs, VoiceMaker, Google TTS sound very human.
Be skeptical. Default to AI_VOICE if genuinely unsure.

Based on your analysis, classify this voice.

Respond ONLY with valid JSON (no markdown):
{
  "verdict": "<AI_VOICE | HUMAN_VOICE | UNCERTAIN>",
  "confidence": <0-100>,
  "reasoning": "<2-3 sentences explaining what you heard>",
  "key_indicators": "<comma-separated list of what gave it away>"
}"""

        audio_part = types.Part.from_bytes(data=audio_bytes, mime_type=mime_type)
        response   = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[prompt, audio_part],
            config=types.GenerateContentConfig(temperature=0.0)
        )

        raw  = response.text.strip()
        raw  = re.sub(r"^```json\s*", "", raw)
        raw  = re.sub(r"\s*```$",     "", raw)
        data = json.loads(raw.strip())

        verdict    = data.get("verdict", "UNCERTAIN")
        confidence = float(data.get("confidence", 50))
        reasoning  = data.get("reasoning", "")
        indicators = data.get("key_indicators", "")

        # Convert to AI probability score (0-100, higher = more likely AI)
        if verdict == "AI_VOICE":
            score = confidence
        elif verdict == "HUMAN_VOICE":
            score = 100 - confidence
        else:
            score = 50

        return {
            "score":      score,
            "verdict":    verdict,
            "confidence": confidence,
            "reasoning":  reasoning,
            "indicators": indicators,
            "label":      f"VoxAI: {verdict.replace('_',' ').title()} ({confidence:.0f}%)",
        }

    except Exception as e:
        return {
            "score":   50,
            "verdict": "UNCERTAIN",
            "label":   f"VoxAI unavailable: {e}",
            "reasoning": "",
            "indicators": "",
        }


# -- COMBINED ANALYSIS -------------------------------------

def analyze_voice(api_key: str, audio_bytes: bytes,
                  filename: str = "audio.wav",
                  mime_type: str = "audio/wav") -> dict:
    """
    Run all 5 layers and combine into final verdict.
    Returns full result dict for UI.
    """
    y, sr = load_audio(audio_bytes, filename)

    # Run DSP layers
    pitch   = analyze_pitch(y, sr)
    rhythm  = analyze_rhythm(y, sr)
    spectrum = analyze_spectrum(y, sr)
    pauses  = analyze_pauses(y, sr)

    # Run Gemini layer
    gemini  = analyze_with_gemini(api_key, audio_bytes, mime_type)

    # Weighted average - Gemini gets more weight
    weights = [0.25, 0.20, 0.25, 0.15, 0.15]
    scores  = [
        pitch["score"],
        rhythm["score"],
        spectrum["score"],
        pauses["score"],
        gemini["score"],
    ]
    final_score = sum(w * s for w, s in zip(weights, scores))

    # Verdict
    if final_score >= 60:
        verdict    = "AI_VOICE"
        verdict_en = "&#129302; AI Generated Voice"
        verdict_ta = "&#2951;&#2980;&#3009; AI &#2953;&#2992;&#3009;&#2997;&#3006;&#2965;&#3021;&#2965;&#3007;&#2991; &#2965;&#3009;&#2992;&#2994;&#3021;"
        color      = "#ff5c7a"
    elif final_score <= 38:
        verdict    = "HUMAN_VOICE"
        verdict_en = "&#128100; Human Voice"
        verdict_ta = "&#2951;&#2980;&#3009; &#2990;&#2985;&#3007;&#2980; &#2965;&#3009;&#2992;&#2994;&#3021;"
        color      = "#69f0ae"
    else:
        verdict    = "UNCERTAIN"
        verdict_en = "&#129300; Not Sure"
        verdict_ta = "&#2984;&#3007;&#2970;&#3021;&#2970;&#2991;&#2990;&#3006;&#2965; &#2970;&#3018;&#2994;&#3021;&#2994; &#2990;&#3009;&#2975;&#3007;&#2991;&#2994;"
        color      = "#ffd97d"

    return {
        "verdict":    verdict,
        "verdict_en": verdict_en,
        "verdict_ta": verdict_ta,
        "color":      color,
        "final_score": round(final_score, 1),
        "layers": {
            "Pitch Variation":    pitch,
            "Rhythm Consistency": rhythm,
            "Frequency Spectrum": spectrum,
            "Pause Patterns":     pauses,
            "VoxAI Analysis": gemini,
        },
        "gemini_reasoning":  gemini.get("reasoning", ""),
        "gemini_indicators": gemini.get("indicators", ""),
    }