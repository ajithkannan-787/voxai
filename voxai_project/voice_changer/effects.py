# -*- coding: utf-8 -*-
"""
Voice Changer - effects.py
24 DSP voice effects
"""

import numpy as np
import librosa
import soundfile as sf
import io
from scipy import signal
from pydub import AudioSegment


# -- UTILS -------------------------------------------------

def load_audio(file_bytes: bytes, filename: str = "audio.wav"):
    try:
        buf = io.BytesIO(file_bytes)
        y, sr = librosa.load(buf, sr=None, mono=True)
        return y, sr
    except Exception:
        try:
            ext = filename.rsplit(".", 1)[-1].lower()
            buf = io.BytesIO(file_bytes)
            seg = AudioSegment.from_file(buf, format=ext)
            seg = seg.set_channels(1).set_frame_rate(22050)
            wav_buf = io.BytesIO()
            seg.export(wav_buf, format="wav")
            wav_buf.seek(0)
            y, sr = librosa.load(wav_buf, sr=None, mono=True)
            return y, sr
        except Exception as e:
            raise ValueError(f"Could not load audio: {e}")


def normalize(y: np.ndarray) -> np.ndarray:
    peak = np.max(np.abs(y))
    if peak > 0:
        return y / peak * 0.9
    return y


def to_wav_bytes(y: np.ndarray, sr: int) -> bytes:
    buf = io.BytesIO()
    sf.write(buf, y, sr, format="WAV")
    buf.seek(0)
    return buf.read()


def preview(y: np.ndarray, sr: int, seconds: int = 5) -> np.ndarray:
    return y[: sr * seconds]


def _add_reverb(y, sr, decay=0.4, delay_ms=200):
    delay_samples = int(sr * delay_ms / 1000)
    out = y.copy()
    if delay_samples < len(y):
        out[delay_samples:] += y[:-delay_samples] * decay
    return out


def _generate_heartbeat(sr, duration):
    total = int(sr * duration)
    hb = np.zeros(total)
    interval = int(sr * 1.0)
    thump_len = int(sr * 0.08)
    t = np.linspace(0, thump_len / sr, thump_len)
    thump = np.sin(2 * np.pi * 55 * t) * np.exp(-30 * t)
    pos = 0
    while pos + thump_len < total:
        hb[pos: pos + thump_len] += thump
        pos2 = pos + int(sr * 0.28)
        if pos2 + thump_len < total:
            hb[pos2: pos2 + thump_len] += thump * 0.6
        pos += interval
    return hb


# -- ORIGINAL 12 EFFECTS -----------------------------------

def male_to_female(y, sr):
    out = librosa.effects.pitch_shift(y, sr=sr, n_steps=4)
    return normalize(out)

def female_to_male(y, sr):
    out = librosa.effects.pitch_shift(y, sr=sr, n_steps=-4)
    return normalize(out)

def child_voice(y, sr):
    out = librosa.effects.pitch_shift(y, sr=sr, n_steps=7)
    out = librosa.effects.time_stretch(out, rate=1.15)
    return normalize(out)

def deep_voice(y, sr):
    out = librosa.effects.pitch_shift(y, sr=sr, n_steps=-6)
    out = librosa.effects.time_stretch(out, rate=0.9)
    return normalize(out)

def chipmunk_voice(y, sr):
    out = librosa.effects.pitch_shift(y, sr=sr, n_steps=10)
    out = librosa.effects.time_stretch(out, rate=1.3)
    return normalize(out)

def elderly_voice(y, sr):
    out = librosa.effects.time_stretch(y, rate=0.78)
    out = librosa.effects.pitch_shift(out, sr=sr, n_steps=-2)
    t = np.linspace(0, len(out) / sr, len(out))
    tremor = 1 + 0.04 * np.sin(2 * np.pi * 5.5 * t)
    out = out * tremor
    return normalize(out)

def whisper_voice(y, sr):
    noise = np.random.normal(0, 0.018, len(y))
    b, a = signal.butter(4, 3000 / (sr / 2), btype="low")
    out = signal.filtfilt(b, a, y)
    out = out * 0.55 + noise
    return normalize(out)

def robot_voice(y, sr):
    t = np.linspace(0, len(y) / sr, len(y))
    carrier = np.sin(2 * np.pi * 80 * t)
    out = y * carrier
    out = _add_reverb(out, sr, decay=0.3, delay_ms=18)
    return normalize(out)

def phone_call(y, sr):
    low  = 300  / (sr / 2)
    high = 3400 / (sr / 2)
    b, a = signal.butter(4, [low, high], btype="band")
    out = signal.filtfilt(b, a, y)
    out = np.clip(out * 1.8, -0.7, 0.7)
    return normalize(out)

def canyon_echo(y, sr):
    out = _add_reverb(y, sr, decay=0.55, delay_ms=380)
    out = _add_reverb(out, sr, decay=0.35, delay_ms=720)
    return normalize(out)

def womb_effect(y, sr):
    b, a = signal.butter(4, 400 / (sr / 2), btype="low")
    muffled = signal.filtfilt(b, a, y) * 0.7
    heartbeat = _generate_heartbeat(sr, len(y) / sr)
    min_len = min(len(muffled), len(heartbeat))
    out = muffled[:min_len] + heartbeat[:min_len] * 0.35
    return normalize(out)

def randomize_effect(y, sr):
    steps = float(np.random.choice([-8, -6, -4, 4, 6, 8, 10]))
    rate  = float(np.random.choice([0.75, 0.85, 1.1, 1.2, 1.3]))
    out = librosa.effects.pitch_shift(y, sr=sr, n_steps=steps)
    out = librosa.effects.time_stretch(out, rate=rate)
    extra = np.random.choice(["robot", "echo", "phone", "none"])
    if extra == "robot":   out = robot_voice(out, sr)
    elif extra == "echo":  out = _add_reverb(out, sr, decay=0.4, delay_ms=200)
    elif extra == "phone": out = phone_call(out, sr)
    return normalize(out)


# -- NEW 12 EFFECTS ----------------------------------------

def grandfather_voice(y, sr):
    """Low pitch + slow + warm bass + gentle tremor."""
    out = librosa.effects.pitch_shift(y, sr=sr, n_steps=-3)
    out = librosa.effects.time_stretch(out, rate=0.82)
    # Warm bass boost
    b, a = signal.butter(2, 400 / (sr / 2), btype="low")
    bass = signal.filtfilt(b, a, out)
    out = out + bass * 0.3
    # Gentle tremor
    t = np.linspace(0, len(out) / sr, len(out))
    tremor = 1 + 0.03 * np.sin(2 * np.pi * 4.5 * t)
    out = out * tremor
    return normalize(out)

def grandmother_voice(y, sr):
    """Soft + slightly high + warm + gentle tremor."""
    out = librosa.effects.pitch_shift(y, sr=sr, n_steps=2)
    out = librosa.effects.time_stretch(out, rate=0.85)
    # Soft high-freq warmth
    b, a = signal.butter(2, 5000 / (sr / 2), btype="low")
    out = signal.filtfilt(b, a, out)
    # Gentle tremor
    t = np.linspace(0, len(out) / sr, len(out))
    tremor = 1 + 0.025 * np.sin(2 * np.pi * 5.0 * t)
    out = out * tremor * 0.85
    return normalize(out)

def baby_toddler(y, sr):
    """Very high + fast + soft lisp effect."""
    out = librosa.effects.pitch_shift(y, sr=sr, n_steps=9)
    out = librosa.effects.time_stretch(out, rate=1.2)
    # Soften harsh frequencies
    b, a = signal.butter(3, 6000 / (sr / 2), btype="low")
    out = signal.filtfilt(b, a, out)
    return normalize(out)

def storyteller_voice(y, sr):
    """Slow + dramatic + slight echo + bass warmth."""
    out = librosa.effects.time_stretch(y, rate=0.8)
    out = librosa.effects.pitch_shift(out, sr=sr, n_steps=-1)
    # Warm bass
    b, a = signal.butter(2, 300 / (sr / 2), btype="low")
    bass = signal.filtfilt(b, a, out)
    out = out + bass * 0.25
    # Subtle echo
    out = _add_reverb(out, sr, decay=0.25, delay_ms=120)
    return normalize(out)

def sleepy_voice(y, sr):
    """Slow + low + slightly slurred."""
    out = librosa.effects.time_stretch(y, rate=0.7)
    out = librosa.effects.pitch_shift(out, sr=sr, n_steps=-3)
    # Muffle slightly
    b, a = signal.butter(3, 2500 / (sr / 2), btype="low")
    out = signal.filtfilt(b, a, out)
    # AM wobble - drowsy feel
    t = np.linspace(0, len(out) / sr, len(out))
    wobble = 1 + 0.06 * np.sin(2 * np.pi * 1.5 * t)
    out = out * wobble
    return normalize(out)

def excited_voice(y, sr):
    """Fast + slightly high + energetic + bright."""
    out = librosa.effects.time_stretch(y, rate=1.25)
    out = librosa.effects.pitch_shift(out, sr=sr, n_steps=2)
    # Boost highs for brightness
    b, a = signal.butter(2, 3000 / (sr / 2), btype="high")
    bright = signal.filtfilt(b, a, out)
    out = out + bright * 0.2
    return normalize(out)

def monster_voice(y, sr):
    """Very deep + distortion + sub-bass rumble."""
    out = librosa.effects.pitch_shift(y, sr=sr, n_steps=-9)
    out = librosa.effects.time_stretch(out, rate=0.8)
    # Hard distortion/clip
    out = np.tanh(out * 3.5) * 0.7
    # Sub-bass layer
    b, a = signal.butter(2, 150 / (sr / 2), btype="low")
    sub = signal.filtfilt(b, a, out)
    out = out + sub * 0.4
    return normalize(out)

def alien_voice(y, sr):
    """Ring modulation + pitch shift + metallic shimmer."""
    out = librosa.effects.pitch_shift(y, sr=sr, n_steps=5)
    # Ring modulation at 120Hz
    t = np.linspace(0, len(out) / sr, len(out))
    ring = np.sin(2 * np.pi * 120 * t)
    out = out * ring
    # Second ring at 340Hz for metallic shimmer
    ring2 = np.sin(2 * np.pi * 340 * t)
    out = out + (y * ring2 * 0.3)
    out = _add_reverb(out, sr, decay=0.25, delay_ms=40)
    return normalize(out)

def ghost_voice(y, sr):
    """Low pitch + eerie reverb + slight reverse echo."""
    out = librosa.effects.pitch_shift(y, sr=sr, n_steps=-4)
    # Reverse echo - eerie feel
    rev = out[::-1]
    echo = _add_reverb(rev, sr, decay=0.4, delay_ms=150)[::-1]
    out = out * 0.7 + echo * 0.4
    # Long reverb tail
    out = _add_reverb(out, sr, decay=0.6, delay_ms=300)
    # Whisper mix
    noise = np.random.normal(0, 0.008, len(out))
    out = out + noise
    return normalize(out)

def underwater_voice(y, sr):
    """Heavy low-pass + wobble modulation."""
    # Very heavy low-pass
    b, a = signal.butter(5, 800 / (sr / 2), btype="low")
    out = signal.filtfilt(b, a, y)
    # Underwater wobble
    t = np.linspace(0, len(out) / sr, len(out))
    wobble = 1 + 0.12 * np.sin(2 * np.pi * 3.5 * t)
    out = out * wobble
    # Add gentle reverb
    out = _add_reverb(out, sr, decay=0.35, delay_ms=80)
    return normalize(out)

def stadium_voice(y, sr):
    """Multiple echoes + wide reverb + crowd feel."""
    out = _add_reverb(y,   sr, decay=0.6, delay_ms=200)
    out = _add_reverb(out, sr, decay=0.5, delay_ms=420)
    out = _add_reverb(out, sr, decay=0.4, delay_ms=680)
    out = _add_reverb(out, sr, decay=0.25, delay_ms=950)
    return normalize(out)

def megaphone_voice(y, sr):
    """Bandpass + overdrive + slight crackle."""
    low  = 500  / (sr / 2)
    high = 4000 / (sr / 2)
    b, a = signal.butter(4, [low, high], btype="band")
    out = signal.filtfilt(b, a, y)
    # Overdrive
    out = np.clip(out * 4.0, -0.85, 0.85)
    # Crackle noise
    crackle = np.random.normal(0, 0.012, len(out))
    out = out + crackle
    return normalize(out)


# -- EFFECT REGISTRY ---------------------------------------

EFFECTS = {
    # Popular
    "Male &rarr; Female":  male_to_female,
    "Female &rarr; Male":  female_to_male,
    "Robot":          robot_voice,
    "Chipmunk":       chipmunk_voice,
    "Deep":           deep_voice,
    "Randomize &#127922;":   randomize_effect,
    # Character
    "Child":          child_voice,
    "Baby / Toddler": baby_toddler,
    "Grandfather":    grandfather_voice,
    "Grandmother":    grandmother_voice,
    "Elderly":        elderly_voice,
    "Storyteller":    storyteller_voice,
    "Sleepy":         sleepy_voice,
    "Excited":        excited_voice,
    # Environment
    "Underwater":     underwater_voice,
    "Stadium":        stadium_voice,
    "Canyon Echo":    canyon_echo,
    "Ghost":          ghost_voice,
    "Womb":           womb_effect,
    # Utility
    "Whisper":        whisper_voice,
    "Phone Call":     phone_call,
    "Megaphone":      megaphone_voice,
    "Alien":          alien_voice,
    "Monster":        monster_voice,
}

EFFECT_EMOJIS = {
    "Male &rarr; Female":  "&#128105;",
    "Female &rarr; Male":  "&#128104;",
    "Robot":          "&#129302;",
    "Chipmunk":       "&#128063;",
    "Deep":           "&#128483;",
    "Randomize &#127922;":   "&#127922;",
    "Child":          "&#129490;",
    "Baby / Toddler": "&#128118;",
    "Grandfather":    "&#128116;",
    "Grandmother":    "&#128117;",
    "Elderly":        "&#129491;",
    "Storyteller":    "&#128214;",
    "Sleepy":         "&#128564;",
    "Excited":        "&#129321;",
    "Underwater":     "&#127754;",
    "Stadium":        "&#127999;",
    "Canyon Echo":    "&#127956;",
    "Ghost":          "&#128123;",
    "Womb":           "&#129728;",
    "Whisper":        "&#129323;",
    "Phone Call":     "&#128222;",
    "Megaphone":      "&#128227;",
    "Alien":          "&#128125;",
    "Monster":        "&#128121;",
}

EFFECT_DESC = {
    "Male &rarr; Female":  "Pitch up +4 semitones",
    "Female &rarr; Male":  "Pitch down -4 semitones",
    "Robot":          "Ring mod + metallic reverb",
    "Chipmunk":       "Very high + very fast",
    "Deep":           "Low pitch + slower",
    "Randomize &#127922;":   "Surprise combo!",
    "Child":          "High pitch + faster",
    "Baby / Toddler": "Very high + soft lisp",
    "Grandfather":    "Low + slow + warm tremor",
    "Grandmother":    "Soft + gentle tremor",
    "Elderly":        "Slow + aged tremor",
    "Storyteller":    "Dramatic + warm echo",
    "Sleepy":         "Slow + drowsy wobble",
    "Excited":        "Fast + bright + energetic",
    "Underwater":     "Muffled + wobble",
    "Stadium":        "Wide reverb + echoes",
    "Canyon Echo":    "Long delay + reflections",
    "Ghost":          "Eerie reverse echo",
    "Womb":           "Muffled + heartbeat",
    "Whisper":        "Soft + breathy",
    "Phone Call":     "Telephone bandpass",
    "Megaphone":      "Overdrive + crackle",
    "Alien":          "Ring mod + metallic",
    "Monster":        "Deep + distortion",
}

EFFECT_CATEGORIES = {
    "&#11088; Popular":     ["Male &rarr; Female", "Female &rarr; Male", "Robot", "Chipmunk", "Deep", "Randomize &#127922;"],
    "&#127917; Character":   ["Child", "Baby / Toddler", "Grandfather", "Grandmother", "Elderly", "Storyteller", "Sleepy", "Excited"],
    "&#127757; Environment": ["Underwater", "Stadium", "Canyon Echo", "Ghost", "Womb"],
    "&#128295; Utility":     ["Whisper", "Phone Call", "Megaphone", "Alien", "Monster"],
}


def apply_effect(y, sr, effect_name, pitch_adjust=0.0, speed_adjust=1.0):
    fn = EFFECTS.get(effect_name)
    if fn is None:
        return normalize(y)
    out = fn(y, sr)
    if pitch_adjust != 0.0:
        out = librosa.effects.pitch_shift(out, sr=sr, n_steps=pitch_adjust)
    if speed_adjust != 1.0:
        out = librosa.effects.time_stretch(out, rate=speed_adjust)
    return normalize(out)