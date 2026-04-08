# -*- coding: utf-8 -*-
"""
BabySense - Model Logic
Gemini classifies audio &rarr; baby cry type / adult voice / other
Returns Tamil + English reason and solution
"""

from google import genai
from google.genai import types
import json, re, random

# -- CRY INFO - Tamil + English ----------------------------
CRY_INFO = {
    "hungry": {
        "emoji": "&#127996;",
        "name_en": "Hunger Cry",
        "name_ta": "&#2986;&#2970;&#3007;&#2991;&#3007;&#2985;&#3021; &#2949;&#2996;&#3009;&#2965;&#3016;",
        "badge_label": "&#127996; Hunger",
        "badge_cls": "hunger",
        "urgency": "&#129001; Medium",
        "reason_en": "Your baby's cry shows a rhythmic, repetitive pattern that builds in intensity - this is the classic hunger cry. Baby is signaling they need food right now.",
        "reason_ta": "&#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016;&#2991;&#3007;&#2985;&#3021; &#2949;&#2996;&#3009;&#2965;&#3016; &#2970;&#3008;&#2992;&#3006;&#2985;, &#2980;&#3007;&#2992;&#3009;&#2990;&#3021;&#2986; &#2980;&#3007;&#2992;&#3009;&#2990;&#3021;&#2986; &#2997;&#2992;&#3009;&#2990;&#3021; pattern-&#2994;&#3021; &#2951;&#2992;&#3009;&#2965;&#3021;&#2965;&#3009; - &#2951;&#2980;&#3009; &#2986;&#2970;&#3007;&#2991;&#3007;&#2985;&#3021; &#2949;&#2996;&#3009;&#2965;&#3016;. &#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016;&#2965;&#3021;&#2965;&#3009; &#2951;&#2986;&#3021;&#2986;&#3019;&#2980;&#3015; &#2953;&#2979;&#2997;&#3009; &#2997;&#3015;&#2979;&#3021;&#2975;&#3009;&#2990;&#3021;.",
        "steps_en": [
            "&#128336; Check when baby last fed - is it time for a feed?",
            "&#127996; Offer breastfeeding or formula bottle immediately",
            "&#128168; Burp gently after every feed to prevent gas",
            "&#128064; Next time, watch for early hunger cues: lip smacking, rooting reflex, sucking fists",
        ],
        "steps_ta": [
            "&#128336; &#2965;&#2975;&#3016;&#2970;&#3007;&#2991;&#3006; &#2958;&#2986;&#3021;&#2986;&#3019; &#2986;&#3006;&#2994;&#3021; &#2965;&#3009;&#2975;&#3009;&#2980;&#3021;&#2980;&#3008;&#2969;&#3021;&#2965; &#2986;&#3006;&#2992;&#3009;&#2969;&#3021;&#2965;",
            "&#127996; &#2953;&#2975;&#2985;&#3015; &#2980;&#3006;&#2991;&#3021;&#2986;&#3021;&#2986;&#3006;&#2994;&#3021; &#2949;&#2994;&#3021;&#2994;&#2980;&#3009; bottle &#2986;&#3006;&#2994;&#3021; &#2965;&#3009;&#2975;&#3009;&#2969;&#3021;&#2965;",
            "&#128168; &#2986;&#3006;&#2994;&#3021; &#2965;&#3009;&#2975;&#3007;&#2980;&#3021;&#2980; &#2986;&#3007;&#2993;&#2965;&#3009; &#2990;&#3014;&#2980;&#3009;&#2997;&#3006; &#2980;&#3019;&#2995;&#3007;&#2994;&#3021; &#2997;&#3016;&#2980;&#3021;&#2980;&#3009; &#2959;&#2986;&#3021;&#2986;&#2990;&#3021; &#2958;&#2975;&#3009;&#2969;&#3021;&#2965;",
            "&#128064; &#2949;&#2975;&#3009;&#2980;&#3021;&#2980; &#2990;&#3009;&#2993;&#3016; &#2986;&#2970;&#3007; &#2965;&#3009;&#2993;&#3007;&#2965;&#2995;&#3021; &#2965;&#2997;&#2985;&#3007;&#2991;&#3009;&#2969;&#3021;&#2965;: &#2953;&#2980;&#2975;&#3009; &#2984;&#2965;&#3021;&#2965;&#3009;&#2997;&#2980;&#3009;, &#2980;&#2994;&#3016; &#2980;&#3007;&#2992;&#3009;&#2986;&#3021;&#2986;&#3009;&#2997;&#2980;&#3009;",
        ],
    },
    "belly_pain": {
        "emoji": "&#128547;",
        "name_en": "Belly Pain / Colic",
        "name_ta": "&#2997;&#2991;&#3007;&#2993;&#3021;&#2993;&#3009; &#2997;&#2994;&#3007; / &#2965;&#3019;&#2994;&#3007;&#2965;&#3021;",
        "badge_label": "&#128547; Pain",
        "badge_cls": "pain",
        "urgency": "&#128308; High",
        "reason_en": "Your baby's high-pitched, sharp cry with sudden pauses indicates gas pain or colic. The intense, inconsolable nature means baby is in real discomfort in the belly.",
        "reason_ta": "&#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016;&#2991;&#3007;&#2985;&#3021; &#2965;&#3010;&#2992;&#3021;&#2990;&#3016;&#2991;&#3006;&#2985;, &#2953;&#2991;&#2992;&#3021;&#2984;&#3021;&#2980; &#2965;&#3009;&#2992;&#2994;&#3007;&#2994;&#3021; &#2997;&#2992;&#3009;&#2990;&#3021; &#2949;&#2996;&#3009;&#2965;&#3016; &#2997;&#3006;&#2991;&#3009; &#2997;&#2994;&#3007; &#2949;&#2994;&#3021;&#2994;&#2980;&#3009; &#2965;&#3019;&#2994;&#3007;&#2965;&#3021; &#2958;&#2985;&#3021;&#2986;&#2980;&#3016; &#2965;&#3006;&#2975;&#3021;&#2975;&#3009;&#2965;&#3007;&#2993;&#2980;&#3009;. &#2951;&#2975;&#3016;&#2997;&#3007;&#2975;&#3006;&#2990;&#2994;&#3021; &#2949;&#2996;&#3009;&#2997;&#2980;&#3009; &#2997;&#2991;&#3007;&#2993;&#3021;&#2993;&#3007;&#2994;&#3021; &#2953;&#2979;&#3021;&#2990;&#3016;&#2991;&#3006;&#2985; &#2997;&#2994;&#3007; &#2951;&#2992;&#3009;&#2965;&#3021;&#2965;&#3007;&#2993;&#2980;&#3009; &#2958;&#2985;&#3021;&#2993;&#3009; &#2949;&#2992;&#3021;&#2980;&#3021;&#2980;&#2990;&#3021;.",
        "steps_en": [
            "&#127744; Gently massage baby's tummy in clockwise circles for 2-3 minutes",
            "&#128692; Try bicycle leg movements - hold legs and rotate gently to release gas",
            "&#129303; Hold baby upright on your shoulder and pat back slowly",
            "&#9877; If crying continues over 30 minutes without relief, consult a doctor",
        ],
        "steps_ta": [
            "&#127744; &#2997;&#2991;&#3007;&#2993;&#3021;&#2993;&#3016; &#2997;&#2994;&#2980;&#3009; &#2986;&#2965;&#3021;&#2965;&#2990;&#3006;&#2965; (clockwise) 2-3 &#2984;&#3007;&#2990;&#3007;&#2975;&#2990;&#3021; &#2990;&#3014;&#2980;&#3009;&#2997;&#3006;&#2965; &#2990;&#2970;&#3006;&#2972;&#3021; &#2986;&#2979;&#3021;&#2979;&#3009;&#2969;&#3021;&#2965;",
            "&#128692; &#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016;&#2991;&#3007;&#2985;&#3021; &#2965;&#3006;&#2994;&#3021;&#2965;&#2995;&#3016; &#2986;&#3007;&#2975;&#3007;&#2980;&#3021;&#2980;&#3009; cycle &#2990;&#3006;&#2980;&#3007;&#2992;&#3007; &#2970;&#3009;&#2980;&#3021;&#2980;&#3009;&#2969;&#3021;&#2965; - &#2997;&#3006;&#2991;&#3009; &#2997;&#3014;&#2995;&#3007;&#2991;&#3015;&#2993;&#3009;&#2990;&#3021;",
            "&#129303; &#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016;&#2991;&#3016; &#2980;&#3019;&#2995;&#3007;&#2994;&#3021; &#2984;&#3015;&#2992;&#3006; &#2997;&#3016;&#2980;&#3021;&#2980;&#3009; &#2990;&#3009;&#2980;&#3009;&#2965;&#3016; &#2990;&#3014;&#2980;&#3009;&#2997;&#3006; &#2980;&#2975;&#3021;&#2975;&#3009;&#2969;&#3021;&#2965;",
            "&#9877; 30 &#2984;&#3007;&#2990;&#3007;&#2975;&#2980;&#3021;&#2980;&#3007;&#2993;&#3021;&#2965;&#3009; &#2990;&#3015;&#2994;&#3021; &#2984;&#3007;&#2993;&#3009;&#2980;&#3021;&#2980;&#3006;&#2990;&#2994;&#3021; &#2949;&#2996;&#3009;&#2980;&#3006;&#2994;&#3021; &#2953;&#2975;&#2985;&#3015; &#2975;&#3006;&#2965;&#3021;&#2975;&#2992;&#3016; &#2986;&#3006;&#2992;&#3009;&#2969;&#3021;&#2965;",
        ],
    },
    "burping": {
        "emoji": "&#128168;",
        "name_en": "Needs to Burp",
        "name_ta": "&#2959;&#2986;&#3021;&#2986;&#2990;&#3021; &#2997;&#3015;&#2979;&#3021;&#2975;&#3009;&#2990;&#3021;",
        "badge_label": "&#128168; Burping",
        "badge_cls": "hunger",
        "urgency": "&#129001; Medium",
        "reason_en": "Baby's short, uncomfortable cry bursts after feeding suggest trapped air in the stomach. This is very common after bottle or breastfeeding - baby just needs help releasing the air bubble.",
        "reason_ta": "&#2986;&#3006;&#2994;&#3021; &#2965;&#3009;&#2975;&#3007;&#2980;&#3021;&#2980; &#2986;&#3007;&#2993;&#2965;&#3009; &#2997;&#2992;&#3009;&#2990;&#3021; &#2965;&#3009;&#2975;&#3021;&#2975;&#3007;&#2991;&#3006;&#2985;, &#2970;&#2969;&#3021;&#2965;&#2975;&#2990;&#3006;&#2985; &#2949;&#2996;&#3009;&#2965;&#3016; &#2997;&#2991;&#3007;&#2993;&#3021;&#2993;&#3007;&#2994;&#3021; &#2965;&#3006;&#2993;&#3021;&#2993;&#3009; &#2970;&#3007;&#2965;&#3021;&#2965;&#3007;&#2991;&#3007;&#2992;&#3009;&#2965;&#3021;&#2965;&#3007;&#2993;&#2980;&#3009; &#2958;&#2985;&#3021;&#2993;&#3009; &#2965;&#3006;&#2975;&#3021;&#2975;&#3009;&#2965;&#3007;&#2993;&#2980;&#3009;. Bottle &#2949;&#2994;&#3021;&#2994;&#2980;&#3009; &#2980;&#3006;&#2991;&#3021;&#2986;&#3021;&#2986;&#3006;&#2994;&#3021; &#2965;&#3009;&#2975;&#3007;&#2980;&#3021;&#2980; &#2986;&#3007;&#2993;&#2965;&#3009; &#2951;&#2980;&#3009; &#2990;&#3007;&#2965;&#2997;&#3009;&#2990;&#3021; &#2970;&#3006;&#2980;&#3006;&#2992;&#2979;&#2990;&#3021;.",
        "steps_en": [
            "&#129303; Hold baby upright against your shoulder firmly",
            "&#128075; Gently pat or rub the back in slow circular motion",
            "&#128260; Try face-down on your lap - support head, pat back gently",
            "&#9201; Be patient - it may take 5-10 minutes for the burp to come",
        ],
        "steps_ta": [
            "&#129303; &#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016;&#2991;&#3016; &#2980;&#3019;&#2995;&#3007;&#2994;&#3021; &#2984;&#3015;&#2992;&#3006; &#2997;&#3016;&#2980;&#3021;&#2980;&#3009; &#2986;&#3007;&#2975;&#3007;&#2969;&#3021;&#2965;",
            "&#128075; &#2990;&#3009;&#2980;&#3009;&#2965;&#3016; &#2990;&#3014;&#2980;&#3009;&#2997;&#3006;&#2965; &#2980;&#2975;&#3021;&#2975;&#3009;&#2969;&#3021;&#2965; &#2949;&#2994;&#3021;&#2994;&#2980;&#3009; &#2997;&#2975;&#3021;&#2975;&#2990;&#3006;&#2965; &#2980;&#2975;&#2997;&#3009;&#2969;&#3021;&#2965;",
            "&#128260; &#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016;&#2991;&#3016; &#2990;&#3009;&#2965;&#2990;&#3021; &#2965;&#3008;&#2996;&#3006;&#2965; &#2990;&#2975;&#3007;&#2991;&#3007;&#2994;&#3021; &#2997;&#3016;&#2980;&#3021;&#2980;&#3009;&#2990;&#3021; &#2990;&#3009;&#2991;&#2993;&#3021;&#2970;&#3007;&#2965;&#3021;&#2965;&#2994;&#3006;&#2990;&#3021;",
            "&#9201; &#2986;&#3018;&#2993;&#3009;&#2990;&#3016;&#2991;&#3006; &#2951;&#2992;&#3009;&#2969;&#3021;&#2965; - &#2959;&#2986;&#3021;&#2986;&#2990;&#3021; &#2997;&#2992; 5-10 &#2984;&#3007;&#2990;&#3007;&#2975;&#2990;&#3021; &#2950;&#2965;&#2994;&#3006;&#2990;&#3021;",
        ],
    },
    "discomfort": {
        "emoji": "&#128560;",
        "name_en": "Discomfort",
        "name_ta": "&#2970;&#2969;&#3021;&#2965;&#2975;&#2990;&#3021; / &#2949;&#2970;&#3020;&#2965;&#2992;&#3007;&#2991;&#2990;&#3021;",
        "badge_label": "&#128534; Discomfort",
        "badge_cls": "disc",
        "urgency": "&#128992; Medium-High",
        "reason_en": "Baby's irregular, fussing cry at a lower pitch suggests general discomfort - not pain, not hunger. Something in baby's environment feels wrong: wet diaper, temperature, tight clothing, or just wanting to be held.",
        "reason_ta": "&#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016;&#2991;&#3007;&#2985;&#3021; &#2980;&#3006;&#2996;&#3021;&#2984;&#3021;&#2980; &#2965;&#3009;&#2992;&#2994;&#3007;&#2994;&#3021; &#2997;&#2992;&#3009;&#2990;&#3021; &#2962;&#2996;&#3009;&#2969;&#3021;&#2965;&#2993;&#3021;&#2993; &#2949;&#2996;&#3009;&#2965;&#3016; &#2970;&#3006;&#2980;&#3006;&#2992;&#2979; &#2970;&#2969;&#3021;&#2965;&#2975;&#2980;&#3021;&#2980;&#3016; &#2965;&#3006;&#2975;&#3021;&#2975;&#3009;&#2965;&#3007;&#2993;&#2980;&#3009;. &#2997;&#2994;&#3007; &#2951;&#2994;&#3021;&#2994;, &#2986;&#2970;&#3007; &#2951;&#2994;&#3021;&#2994; - &#2950;&#2985;&#3006; &#2959;&#2980;&#3019; &#2970;&#2992;&#3007;&#2991;&#3007;&#2994;&#3021;&#2994;&#3016;: nappy, temperature, &#2953;&#2975;&#3016;, &#2949;&#2994;&#3021;&#2994;&#2980;&#3009; &#2980;&#3010;&#2965;&#3021;&#2965;&#2979;&#3009;&#2990;&#3021;.",
        "steps_en": [
            "&#128118; Check diaper - change immediately if wet or soiled",
            "&#127777; Check room temperature - ideal is 20-22°C (68-72°F)",
            "&#128085; Check clothing for tight elastic, tags, or anything scratching skin",
            "&#129330; Try swaddling snugly or slow rhythmic rocking in your arms",
        ],
        "steps_ta": [
            "&#128118; Nappy &#2986;&#3006;&#2992;&#3009;&#2969;&#3021;&#2965; - &#2984;&#2985;&#3016;&#2974;&#3021;&#2970;&#3007;&#2992;&#3009;&#2984;&#3021;&#2980;&#3006; &#2953;&#2975;&#2985;&#3015; &#2990;&#3006;&#2980;&#3021;&#2980;&#3009;&#2969;&#3021;&#2965;",
            "&#127777; &#2949;&#2993;&#3016; temperature &#2986;&#3006;&#2992;&#3009;&#2969;&#3021;&#2965; - 20-22°C &#2970;&#2992;&#3007;&#2991;&#3006;&#2985; temperature",
            "&#128085; &#2953;&#2975;&#3016;&#2991;&#3007;&#2994;&#3021; &#2951;&#2993;&#3009;&#2965;&#3021;&#2965;&#2990;&#3006;&#2985; elastic, tag, &#2949;&#2994;&#3021;&#2994;&#2980;&#3009; &#2965;&#3008;&#2993;&#3009;&#2997;&#2980;&#3009; &#2951;&#2992;&#3009;&#2965;&#3021;&#2965;&#3006; &#2986;&#3006;&#2992;&#3009;&#2969;&#3021;&#2965;",
            "&#129330; &#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016;&#2991;&#3016; &#2980;&#3009;&#2979;&#3007;&#2991;&#3007;&#2994;&#3021; &#2970;&#3009;&#2993;&#3021;&#2993;&#3007; (swaddle) &#2990;&#3014;&#2980;&#3009;&#2997;&#3006;&#2965; &#2950;&#2975;&#3021;&#2975;&#3009;&#2969;&#3021;&#2965;",
        ],
    },
    "tired": {
        "emoji": "&#128564;",
        "name_en": "Tired Cry",
        "name_ta": "&#2980;&#3010;&#2965;&#3021;&#2965;&#2990;&#3007;&#2985;&#3021;&#2990;&#3016; &#2949;&#2996;&#3009;&#2965;&#3016;",
        "badge_label": "&#128564; Tired",
        "badge_cls": "tired",
        "urgency": "&#129002; Low",
        "reason_en": "Baby's weak, whiny cry that gradually fades and comes back is a classic tired cry. Baby is overtired and struggling to fall asleep - they need a calm, dark, quiet environment to settle down.",
        "reason_ta": "&#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016;&#2991;&#3007;&#2985;&#3021; &#2990;&#3014;&#2994;&#3021;&#2994;&#3007;&#2991;, &#2965;&#3009;&#2985;&#3007;&#2984;&#3021;&#2980; &#2965;&#3009;&#2992;&#2994;&#3007;&#2994;&#3021; &#2997;&#2992;&#3009;&#2990;&#3021; &#2949;&#2996;&#3009;&#2965;&#3016; &#2980;&#3010;&#2965;&#3021;&#2965;&#2990;&#3007;&#2985;&#3021;&#2990;&#3016;&#2991;&#3016; &#2965;&#3006;&#2975;&#3021;&#2975;&#3009;&#2965;&#3007;&#2993;&#2980;&#3009;. &#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016; &#2990;&#3007;&#2965;&#2997;&#3009;&#2990;&#3021; &#2965;&#2995;&#3016;&#2986;&#3021;&#2986;&#3006;&#2965; &#2951;&#2992;&#3009;&#2965;&#3021;&#2965;&#3009;, &#2980;&#3010;&#2969;&#3021;&#2965; &#2990;&#3009;&#2975;&#3007;&#2991;&#2994; - &#2949;&#2990;&#3016;&#2980;&#3007;&#2991;&#3006;&#2985; &#2970;&#3010;&#2996;&#2994;&#3021; &#2997;&#3015;&#2979;&#3021;&#2975;&#3009;&#2990;&#3021;.",
        "steps_en": [
            "&#128161; Dim all lights and reduce noise around the baby immediately",
            "&#129330; Rock baby slowly and gently - same rhythm every time helps",
            "&#127925; Sing a soft lullaby or play white noise / fan sound",
            "&#128719; Put baby in crib when drowsy but still slightly awake - don't wait till fully asleep",
        ],
        "steps_ta": [
            "&#128161; &#2953;&#2975;&#2985;&#3015; &#2997;&#3007;&#2995;&#2965;&#3021;&#2965;&#3009;&#2965;&#2995;&#3016; &#2965;&#3009;&#2993;&#3016;&#2980;&#3021;&#2980;&#3009; &#2970;&#2980;&#3021;&#2980;&#2990;&#3021; &#2986;&#3019;&#2975;&#3006;&#2990;&#2994;&#3021; &#2951;&#2992;&#3009;&#2969;&#3021;&#2965;",
            "&#129330; &#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016;&#2991;&#3016; &#2990;&#3014;&#2980;&#3009;&#2997;&#3006;&#2965;, &#2962;&#2992;&#3015; rhythm-&#2994;&#3021; &#2950;&#2975;&#3021;&#2975;&#3009;&#2969;&#3021;&#2965;",
            "&#127925; &#2994;&#2994;&#3021;&#2994;&#3006;&#2986;&#3006;&#2991;&#3021; &#2986;&#3006;&#2975;&#3009;&#2969;&#3021;&#2965; &#2949;&#2994;&#3021;&#2994;&#2980;&#3009; white noise / fan &#2970;&#2980;&#3021;&#2980;&#2990;&#3021; &#2986;&#3019;&#2975;&#3009;&#2969;&#3021;&#2965;",
            "&#128719; &#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016; &#2965;&#2979;&#3021;&#2979;&#3016; &#2970;&#3018;&#2992;&#3009;&#2965;&#3009;&#2990;&#3021; &#2986;&#3019;&#2980;&#3015; crib-&#2994;&#3021; &#2997;&#3016;&#2991;&#3009;&#2969;&#3021;&#2965; - &#2980;&#3010;&#2969;&#3021;&#2965;&#3007;&#2975;&#3021;&#2975; &#2986;&#3007;&#2993;&#2965;&#3009; &#2997;&#3016;&#2965;&#3021;&#2965;&#3006;&#2980;&#3008;&#2969;&#3021;&#2965;",
        ],
    },
}

NON_CRY_INFO = {
    "adult_voice": {
        "emoji": "&#128483;",
        "name_en": "Adult Voice Detected",
        "name_ta": "&#2986;&#3014;&#2992;&#3007;&#2991;&#2997;&#2992;&#3021; &#2965;&#3009;&#2992;&#2994;&#3021; &#2965;&#2979;&#3021;&#2975;&#2993;&#3007;&#2991;&#2986;&#3021;&#2986;&#2975;&#3021;&#2975;&#2980;&#3009;",
        "message_en": "This recording contains an adult human voice, not a baby cry. Please record your baby's actual crying sound for accurate analysis.",
        "message_ta": "&#2951;&#2984;&#3021;&#2980; recording-&#2994;&#3021; &#2986;&#3014;&#2992;&#3007;&#2991;&#2997;&#2992;&#3021; &#2965;&#3009;&#2992;&#2994;&#3021; &#2951;&#2992;&#3009;&#2965;&#3021;&#2965;&#3009;, &#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016;&#2991;&#3007;&#2985;&#3021; &#2949;&#2996;&#3009;&#2965;&#3016; &#2951;&#2994;&#3021;&#2994;. &#2970;&#2992;&#3007;&#2991;&#3006;&#2985; &#2986;&#2965;&#3009;&#2986;&#3021;&#2986;&#3006;&#2991;&#3021;&#2997;&#3009;&#2965;&#3021;&#2965;&#3009; &#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016; &#2949;&#2996;&#3009;&#2990;&#3021;&#2986;&#3019;&#2980;&#3009; &#2986;&#2980;&#3007;&#2997;&#3009; &#2970;&#3014;&#2991;&#3021;&#2991;&#3009;&#2969;&#3021;&#2965;.",
        "bell": True,
        "kindel": True,
    },
    "other_sound": {
        "emoji": "&#128266;",
        "name_en": "No Baby Cry Detected",
        "name_ta": "&#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016; &#2949;&#2996;&#3009;&#2965;&#3016; &#2965;&#2979;&#3021;&#2975;&#2993;&#3007;&#2991;&#2986;&#3021;&#2986;&#2975;&#2997;&#3007;&#2994;&#3021;&#2994;&#3016;",
        "message_en": "No baby cry was detected in this audio. Please hold the microphone closer to your baby and try recording again.",
        "message_ta": "&#2951;&#2984;&#3021;&#2980; audio-&#2997;&#3007;&#2994;&#3021; &#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016;&#2991;&#3007;&#2985;&#3021; &#2949;&#2996;&#3009;&#2965;&#3016; &#2965;&#3015;&#2975;&#3021;&#2965;&#2997;&#3007;&#2994;&#3021;&#2994;&#3016;. microphone-&#2960; &#2965;&#3009;&#2996;&#2984;&#3021;&#2980;&#3016;&#2965;&#3021;&#2965;&#3009; &#2949;&#2992;&#3009;&#2965;&#3015; &#2997;&#3016;&#2980;&#3021;&#2980;&#3009; &#2990;&#3008;&#2979;&#3021;&#2975;&#3009;&#2990;&#3021; &#2986;&#2980;&#3007;&#2997;&#3009; &#2970;&#3014;&#2991;&#3021;&#2991;&#3009;&#2969;&#3021;&#2965;.",
        "bell": True,
        "kindel": False,
    },
    "silence": {
        "emoji": "&#128263;",
        "name_en": "Audio is Silent",
        "name_ta": "&#2962;&#2994;&#3007; &#2986;&#2980;&#3007;&#2997;&#3006;&#2965;&#2997;&#3007;&#2994;&#3021;&#2994;&#3016;",
        "message_en": "The recording is silent or too quiet. Please check your microphone settings and try again.",
        "message_ta": "Recording-&#2994;&#3021; &#2958;&#2984;&#3021;&#2980; &#2970;&#2980;&#3021;&#2980;&#2990;&#3009;&#2990;&#3021; &#2951;&#2994;&#3021;&#2994;. microphone &#2970;&#2992;&#3007;&#2991;&#3006;&#2965; &#2951;&#2992;&#3009;&#2965;&#3021;&#2965;&#3007;&#2993;&#2980;&#3006; &#2958;&#2985; &#2986;&#3006;&#2992;&#3009;&#2969;&#3021;&#2965;.",
        "bell": True,
        "kindel": False,
    },
}


def analyze_baby_cry(
    api_key:    str,
    audio_bytes: bytes,
    mime_type:  str   = "audio/wav",
    age:        str   = "&#2980;&#3014;&#2992;&#3007;&#2991;&#2994; / Not sure",
    last_fed:   str   = "&#2980;&#3014;&#2992;&#3007;&#2991;&#2994; / Not sure",
    last_slept: str   = "&#2980;&#3014;&#2992;&#3007;&#2991;&#2994; / Not sure",
    duration:   str   = "&#2980;&#3014;&#2992;&#3007;&#2991;&#2994; / Not sure",
    perception: str   = "&#2980;&#3014;&#2992;&#3007;&#2991;&#2994; / Not sure",
) -> dict:
    import datetime
    client = genai.Client(api_key=api_key, http_options={"api_version": "v1"})
    current_time = datetime.datetime.now().strftime("%I:%M %p")

    prompt = f"""You are BabySense AI - an expert infant cry audio classifier trained on neonatal sound patterns.

[CONTEXT - Use this to improve accuracy. Ignore fields marked "&#2980;&#3014;&#2992;&#3007;&#2991;&#2994; / Not sure"]
  - Baby Age:         {age}
  - Last Fed:         {last_fed}
  - Last Slept:       {last_slept}
  - Cry Duration:     {duration}
  - Parent hears:     {perception}
  - Current Time:     {current_time}

[CONTEXT RULES - Apply only if value is NOT "&#2980;&#3014;&#2992;&#3007;&#2991;&#2994; / Not sure"]
  - If last_fed is "4+ hrs ago" &rarr; hungry is highly likely
  - If last_fed is "< 1 hr ago" and duration is "5+ mins" &rarr; belly_pain or burping likely
  - If last_slept is "< 1 hr ago" &rarr; tired unlikely
  - If age is "0-3 months" and time is evening/night &rarr; belly_pain (colic) more common
  - If perception is "Repetitive / Neh-like" &rarr; hungry
  - If perception is "Sharp Screaming" &rarr; belly_pain
  - If perception is "Whimpering / Breathy / Owh-like" &rarr; tired
  - If perception is "Fading in and out" &rarr; discomfort or tired

STEP 1 - Listen carefully. What type of audio is this?
  - baby_cry    - ANY infant/baby cry, wail, whimper, or fuss sound (NO words or speech — pure cry sounds)
  - adult_voice - ONLY if audio contains clear adult human SPEECH with actual words or sentences (NOT baby crying)
  - other_sound - music, noise, animals, or completely non-human sounds
  - silence     - very quiet or no sound at all

  ⚠️ CRITICAL RULE: Baby cries are human sounds but contain ZERO spoken words or language.
  If you hear crying, wailing, whimpering, or fussing from an infant → ALWAYS classify as baby_cry.
  NEVER classify a baby cry as adult_voice. Only use adult_voice if you clearly hear spoken words.
  When in doubt → always choose baby_cry.

STEP 2 - If baby_cry, analyze these acoustic features very carefully.
  IGNORE background noise like fans, TV, or room echo - focus ONLY on the baby's cry sound.

  PITCH:     Is the cry high-pitched (sharp/piercing) or low-pitched (soft/dull)?
  RHYTHM:    Is it regular & repetitive OR irregular & random?
  INTENSITY: Does it build up over time, stay constant, or gradually fade away?
  PAUSES:    Are there sharp sudden stops between cry bursts?
  TEXTURE:   Is it sharp/piercing, whiny/weak, or fussy/mumbling?
  SIGNATURE: Listen carefully for 'Neh' (hungry), 'Owh' (tired), 'Eair' (pain/gas)

  Classify by combining AUDIO features + CONTEXT clues:
  - hungry      - medium pitch, rhythmic & repetitive pattern, builds steadily, 'Neh'-like sound
  - belly_pain  - very high pitched, sharp & piercing, sudden bursts with abrupt pauses, 'Eair'-like sound
  - burping     - short burst cries, medium pitch, stops and restarts quickly, happens soon after feeding
  - discomfort  - low to medium pitch, irregular & fussy, whimpering, grumbling quality
  - tired       - low pitch, weak & whiny, gradually fades, slow rhythm, 'Owh' breathy sound

  ACCURACY RULES:
  - Use context clues (last fed, last slept, time of day) to confirm or adjust your classification
  - If audio features match two types, use context to break the tie
  - Be decisive — always pick the SINGLE best matching label with highest confidence

Respond ONLY with valid JSON (no markdown):
{{
  "audio_type": "<baby_cry | adult_voice | other_sound | silence>",
  "cry_label": "<hungry | belly_pain | burping | discomfort | tired | null>",
  "confidence": <0-100>,
  "all_scores": {{
    "hungry": <0-100>,
    "belly_pain": <0-100>,
    "burping": <0-100>,
    "discomfort": <0-100>,
    "tired": <0-100>
  }},
  "audio_clues": "<1 sentence: describe the exact pitch, rhythm and intensity you heard>",
  "explanation_en": "<2 sentences explaining which acoustic features AND context led to this classification>"
}}
If NOT baby_cry &rarr; cry_label: null, all_scores all 0."""

    audio_part = types.Part.from_bytes(data=audio_bytes, mime_type=mime_type)

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[prompt, audio_part],
        config=types.GenerateContentConfig(temperature=0.0)
    )

    raw = response.text.strip()
    raw = re.sub(r"^```json\s*", "", raw)
    raw = re.sub(r"\s*```$", "", raw)
    data = json.loads(raw.strip())

    audio_type  = data.get("audio_type", "baby_cry")
    cry_label   = data.get("cry_label") or "hungry"
    confidence  = float(data.get("confidence", 70))
    all_scores  = data.get("all_scores", {l: 20 for l in CRY_INFO})
    audio_clues = data.get("audio_clues", "")
    explain_en  = data.get("explanation_en", "")

    # Non-cry response
    if audio_type in NON_CRY_INFO:
        return {
            "type":        "non_cry",
            "audio_type":  audio_type,
            "info":        NON_CRY_INFO[audio_type],
            "explanation": explain_en,
            "audio_clues": audio_clues,
        }

    # Baby cry response
    if cry_label not in CRY_INFO:
        cry_label = max(all_scores, key=all_scores.get) if all_scores else "hungry"

    info = CRY_INFO[cry_label]
    return {
        "type":       "baby_cry",
        "label":      cry_label,
        "info":       info,
        "confidence": confidence,
        "all_scores": all_scores,
        "audio_clues": audio_clues,
        "explanation": explain_en,
    }


_LULLABY_MOODS = {
    "tired":      "very tired and sleepy, struggling to fall asleep",
    "hungry":     "hungry and crying for milk",
    "belly_pain": "suffering from belly pain or colic",
    "burping":    "uncomfortable after feeding and needs to burp",
    "discomfort": "fussy and uncomfortable for no clear reason",
}

def _generate_fresh_lyrics(client, cry_label: str) -> str:
    mood = _LULLABY_MOODS.get(cry_label, _LULLABY_MOODS["tired"])
    seed = random.randint(1, 99999)
    prompt = f"""Write a short, beautiful, original Tamil lullaby (Thaalaattu) for a baby who is {mood}.
Rules:
- Write exactly 3 stanzas of 4 lines each
- Use traditional Tamil lullaby words like &#2980;&#3006;&#2994;&#3015;&#2994;&#3019;, &#2965;&#2979;&#3021;&#2979;&#3015;, &#2990;&#2979;&#3007;&#2991;&#3015;, &#2980;&#2969;&#3021;&#2965;&#2990;&#3015; naturally
- Every line must be NEW and ORIGINAL (seed: {seed})
- Only Tamil lyrics, no English, no transliteration
- Make it soothing, warm, and poetic
Output ONLY the Tamil lyrics, nothing else."""
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text.strip()


def _pcm_to_wav(pcm_bytes: bytes, sample_rate: int = 24000,
                num_channels: int = 1, bits: int = 16) -> bytes:
    """Wrap raw PCM bytes in a proper WAV header so browsers can play it."""
    import struct, io
    data_size   = len(pcm_bytes)
    byte_rate   = sample_rate * num_channels * (bits // 8)
    block_align = num_channels * (bits // 8)
    buf = io.BytesIO()
    # RIFF header
    buf.write(b"RIFF")
    buf.write(struct.pack("<I", 36 + data_size))  # file size - 8
    buf.write(b"WAVE")
    # fmt chunk
    buf.write(b"fmt ")
    buf.write(struct.pack("<I", 16))              # chunk size
    buf.write(struct.pack("<H", 1))               # PCM format
    buf.write(struct.pack("<H", num_channels))
    buf.write(struct.pack("<I", sample_rate))
    buf.write(struct.pack("<I", byte_rate))
    buf.write(struct.pack("<H", block_align))
    buf.write(struct.pack("<H", bits))
    # data chunk
    buf.write(b"data")
    buf.write(struct.pack("<I", data_size))
    buf.write(pcm_bytes)
    return buf.getvalue()


def generate_lullaby(api_key: str, cry_label: str):
    """
    2-step lullaby:
    Step 1 - gemini-2.0-flash generates fresh Tamil lyrics
    Step 2 - gemini-2.5-flash-preview-tts sings those lyrics
    Returns WAV bytes or None if failed.
    """
    import base64
    try:
        client_text = genai.Client(api_key=api_key, http_options={"api_version": "v1"})
        client_tts  = genai.Client(api_key=api_key, http_options={"api_version": "v1alpha"})

        # Step 1 - Generate fresh lyrics
        lyrics = _generate_fresh_lyrics(client_text, cry_label)

        # Step 2 - Sing those lyrics
        sing_prompt = f"""You are a Tamil mother. Sing this lullaby slowly, softly and melodically - like a real mother singing to her baby. Stretch each note gently. Do not rush.

{lyrics}"""

        response = client_tts.models.generate_content(
            model="gemini-2.5-flash-preview-tts",
            contents=sing_prompt,
            config=types.GenerateContentConfig(
                response_modalities=["AUDIO"],
                speech_config=types.SpeechConfig(
                    voice_config=types.VoiceConfig(
                        prebuilt_voice_config=types.PrebuiltVoiceConfig(
                            voice_name="Aoede"
                        )
                    )
                ),
            ),
        )

        part = None
        if (response.candidates and
                response.candidates[0].content and
                response.candidates[0].content.parts):
            part = response.candidates[0].content.parts[0].inline_data

        if not part or not part.data:
            # Retry once with simpler lyrics
            print("TTS: Empty response, retrying with simpler prompt...")
            simple_prompt = f"Sing a soft Tamil lullaby for a baby. Say &#2980;&#3006;&#2994;&#3015;&#2994;&#3019; &#2965;&#2979;&#3021;&#2979;&#3015; &#2980;&#3010;&#2969;&#3021;&#2965;&#3009; slowly and gently."
            response = client_tts.models.generate_content(
                model="gemini-2.5-flash-preview-tts",
                contents=simple_prompt,
                config=types.GenerateContentConfig(
                    response_modalities=["AUDIO"],
                    speech_config=types.SpeechConfig(
                        voice_config=types.VoiceConfig(
                            prebuilt_voice_config=types.PrebuiltVoiceConfig(
                                voice_name="Aoede"
                            )
                        )
                    ),
                ),
            )
            if (response.candidates and
                    response.candidates[0].content and
                    response.candidates[0].content.parts):
                part = response.candidates[0].content.parts[0].inline_data

        if not part or not part.data:
            print("TTS error: Empty response even after retry")
            return None

        raw_data  = part.data
        mime_type = part.mime_type

        if "wav" in mime_type.lower():
            if isinstance(raw_data, str):
                return base64.b64decode(raw_data)
            return raw_data

        sample_rate = 24000
        if "rate=" in mime_type:
            try:
                sample_rate = int(mime_type.split("rate=")[-1].split(";")[0])
            except Exception:
                pass

        if isinstance(raw_data, str):
            raw_data = base64.b64decode(raw_data)

        return _pcm_to_wav(raw_data, sample_rate=sample_rate)

    except Exception as e:
        print(f"TTS error: {e}")
        return None