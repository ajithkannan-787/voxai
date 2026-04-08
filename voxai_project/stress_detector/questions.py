# -*- coding: utf-8 -*-
"""
Stress Detector - questions.py
14 questions in batches of 5, scoring logic, voice prompts
"""

# -- ALL 14 QUESTIONS --------------------------------------

QUESTIONS = [
    {
        "id": 1,
        "text": "How would you describe your mind right now?",
        "emoji": "&#129504;",
        "options": {
            "A": {"text": "Calm & clear &#128524;",        "score": 0},
            "B": {"text": "A little restless &#128528;",    "score": 1},
            "C": {"text": "Overthinking a lot &#128565;",   "score": 2},
            "D": {"text": "Totally overwhelmed &#128534;",  "score": 3},
        }
    },
    {
        "id": 2,
        "text": "How has your sleep been lately?",
        "emoji": "&#128564;",
        "options": {
            "A": {"text": "Deep, restful sleep &#128564;",       "score": 0},
            "B": {"text": "Sleeping late but okay &#128578;",    "score": 1},
            "C": {"text": "Mind racing at night &#128533;",      "score": 2},
            "D": {"text": "Can't sleep properly &#128542;",      "score": 3},
        }
    },
    {
        "id": 3,
        "text": "Where is the pressure coming from right now?",
        "emoji": "&#127955;",
        "options": {
            "A": {"text": "No pressure right now &#128578;",   "score": 0},
            "B": {"text": "Study or work &#128218;&#128188;",         "score": 1},
            "C": {"text": "Family or relationships &#127968;", "score": 2},
            "D": {"text": "Everything at once &#128565;",      "score": 3},
        }
    },
    {
        "id": 4,
        "text": "What's your energy level right now?",
        "emoji": "&#9889;",
        "options": {
            "A": {"text": "8-10 - Feeling great! &#128170;",    "score": 0},
            "B": {"text": "5-7 - Decent energy &#128578;",      "score": 1},
            "C": {"text": "3-4 - Running low &#128533;",        "score": 2},
            "D": {"text": "1-2 - Completely drained &#128542;", "score": 3},
        }
    },
    {
        "id": 5,
        "text": "Do you have someone to talk to when things get hard?",
        "emoji": "&#129309;",
        "options": {
            "A": {"text": "Yes, strong support &#129309;",       "score": 0},
            "B": {"text": "A few people &#128578;",              "score": 1},
            "C": {"text": "Rarely feel supported &#128528;",     "score": 2},
            "D": {"text": "No, feel completely alone &#128532;", "score": 3},
        }
    },
    {
        "id": 6,
        "text": "When you think about your future, how do you feel?",
        "emoji": "&#128302;",
        "options": {
            "A": {"text": "Positive and hopeful &#127752;",  "score": 0},
            "B": {"text": "Confused but okay &#129300;",     "score": 1},
            "C": {"text": "Fearful and doubtful &#128543;",  "score": 2},
            "D": {"text": "Hopeless &#128547;",              "score": 3},
        }
    },
    {
        "id": 7,
        "text": "How was your day today?",
        "emoji": "&#9728;",
        "options": {
            "A": {"text": "Really good, lots of positives &#128522;",  "score": 0},
            "B": {"text": "Normal, nothing special &#128578;",         "score": 1},
            "C": {"text": "Tough, felt drained &#128533;",             "score": 2},
            "D": {"text": "Terrible, everything went wrong &#128534;", "score": 3},
        }
    },
    {
        "id": 8,
        "text": "How do you react when small problems come up?",
        "emoji": "&#9889;",
        "options": {
            "A": {"text": "Handle it easily &#128170;",      "score": 0},
            "B": {"text": "Get a little tense &#128556;",    "score": 1},
            "C": {"text": "Overthink it a lot &#129327;",    "score": 2},
            "D": {"text": "Panic or shut down &#128560;",    "score": 3},
        }
    },
    {
        "id": 9,
        "text": "Did you eat well today?",
        "emoji": "&#127997;",
        "options": {
            "A": {"text": "Yes, proper meals on time &#128522;",      "score": 0},
            "B": {"text": "Mostly okay, skipped one meal &#128578;",  "score": 1},
            "C": {"text": "Not really, just snacks &#128533;",        "score": 2},
            "D": {"text": "Barely ate anything &#128542;",            "score": 3},
        }
    },
    {
        "id": 10,
        "text": "If a friend suggested a plan right now, what would you say?",
        "emoji": "&#127881;",
        "options": {
            "A": {"text": "Yes! Let's go! &#127881;",                 "score": 0},
            "B": {"text": "Maybe, depends on the plan &#128578;",     "score": 1},
            "C": {"text": "Not today, I'm tired &#128533;",           "score": 2},
            "D": {"text": "Please leave me alone &#128542;",          "score": 3},
        }
    },
    {
        "id": 11,
        "text": "What's your age group?",
        "emoji": "&#127874;",
        "options": {
            "A": {"text": "Below 18 &#129490;",   "score": 0},
            "B": {"text": "18-24 &#127891;",      "score": 1},
            "C": {"text": "25-35 &#128188;",      "score": 1},
            "D": {"text": "Above 35 &#128104;‍&#128105;‍&#128103;", "score": 1},
        }
    },
    {
        "id": 12,
        "text": "What are you mostly occupied with these days?",
        "emoji": "&#128203;",
        "options": {
            "A": {"text": "Studying &#128218;",                           "score": 1},
            "B": {"text": "Working &#128188;",                            "score": 1},
            "C": {"text": "Searching / on a break ⏳",             "score": 2},
            "D": {"text": "Juggling multiple responsibilities &#128565;", "score": 3},
        }
    },
    {
        "id": 13,
        "text": "How much screen time do you get daily?",
        "emoji": "&#128241;",
        "options": {
            "A": {"text": "Less than 2 hours &#128245;", "score": 0},
            "B": {"text": "2-4 hours &#128241;",         "score": 1},
            "C": {"text": "4-6 hours &#128187;",         "score": 2},
            "D": {"text": "6+ hours &#129504;&#128293;",        "score": 3},
        }
    },
    {
        "id": 14,
        "text": "Do you feel lonely or disconnected from people?",
        "emoji": "&#128173;",
        "options": {
            "A": {"text": "Rarely &#129303;",         "score": 0},
            "B": {"text": "Sometimes &#128528;",       "score": 1},
            "C": {"text": "Often &#128532;",           "score": 2},
            "D": {"text": "Almost always &#128542;",   "score": 3},
        }
    },
]

# Batches of 5
QUESTION_BATCHES = [
    QUESTIONS[0:5],
    QUESTIONS[5:10],
    QUESTIONS[10:14],
]

BATCH_LABELS = ["Questions 1-5", "Questions 6-10", "Questions 11-14"]

# -- VOICE PROMPTS -----------------------------------------

VOICE_PROMPTS = [
    "How was your day today? Just talk freely - anything on your mind.",
    "How are you honestly feeling right now? Don't hold back.",
    "Describe your morning. What kind of mood did you wake up in?",
    "What's the one thing that's been weighing on you the most lately?",
    "If someone asked how you are, what would you honestly tell them?",
    "Talk about anything - your day, your stress, your feelings.",
    "What's been going on in your life recently? Just speak naturally.",
    "How has this week been treating you? Tell us everything.",
]

# -- SCORING -----------------------------------------------

def calculate_score(answers: dict) -> dict:
    total        = 0
    answered     = 0
    skipped      = 0
    max_possible = 0

    for q in QUESTIONS:
        qid    = q["id"]
        answer = answers.get(qid)
        if answer and answer != "skip" and answer in q["options"]:
            pts = q["options"][answer]["score"]
            total        += pts
            max_possible += 3
            answered     += 1
        elif answer == "skip":
            skipped += 1

    normalized = round((total / max_possible) * 15) if max_possible > 0 else 0

    return {
        "raw_score":    total,
        "normalized":   normalized,
        "answered":     answered,
        "skipped":      skipped,
        "max_possible": max_possible,
    }


def get_stress_level(score: int) -> dict:
    if score <= 4:
        return {
            "level":      "LOW",
            "emoji":      "&#129002;",
            "label":      "Low Stress",
            "color":      "#69f0ae",
            "text_en":    "You're in a good place. Keep up what's working.",
            "text_ta":    "&#2984;&#3008; &#2984;&#2994;&#3021;&#2994;&#3006; &#2951;&#2992;&#3009;&#2965;&#3021;&#2965;. &#2951;&#2980;&#3015; pace-&#2994; &#2980;&#3018;&#2975;&#2992;&#3009;.",
        }
    elif score <= 8:
        return {
            "level":      "MILD",
            "emoji":      "&#129001;",
            "label":      "Mild Stress",
            "color":      "#ffd97d",
            "text_en":    "Some stress is there. Small habit changes will help.",
            "text_ta":    "&#2965;&#3018;&#2974;&#3021;&#2970;&#2990;&#3021; stress &#2951;&#2992;&#3009;&#2965;&#3021;&#2965;&#3009;. &#2970;&#3007;&#2985;&#3021;&#2985; changes &#2986;&#3019;&#2980;&#3009;&#2990;&#3021;.",
        }
    elif score <= 12:
        return {
            "level":      "MODERATE",
            "emoji":      "&#128992;",
            "label":      "Moderate Stress",
            "color":      "#ffab40",
            "text_en":    "Noticeable stress. Self-care and talking to someone will help.",
            "text_ta":    "Stress &#2980;&#3014;&#2992;&#3007;&#2991;&#3009;&#2980;&#3009;. Self-care &#2990;&#3007;&#2965; &#2990;&#3009;&#2965;&#3021;&#2965;&#3007;&#2991;&#2990;&#3021;.",
        }
    else:
        return {
            "level":      "HIGH",
            "emoji":      "&#128308;",
            "label":      "High Stress",
            "color":      "#ff5c7a",
            "text_en":    "High stress detected. You don't have to handle this alone.",
            "text_ta":    "Stress &#2990;&#3007;&#2965;&#2997;&#3009;&#2990;&#3021; &#2949;&#2980;&#3007;&#2965;&#2990;&#3021;. &#2984;&#3008; &#2980;&#2985;&#3007;&#2991;&#3006; &#2951;&#2994;&#3021;&#2994;.",
        }


SOLUTIONS = {
    "LOW": {
        "immediate": [
            "Take a 5-minute walk outside &#128694;",
            "Drink a full glass of water &#128167;",
            "Smile at yourself in the mirror &#128522;",
        ],
        "today": [
            "Maintain your current routine",
            "Connect with a friend or family member",
            "Get to bed on time tonight",
        ],
        "this_week": [
            "Keep screen time in check",
            "Add a light exercise habit",
            "Try journaling your wins each day",
        ],
    },
    "MILD": {
        "immediate": [
            "Step away from your screen for 10 minutes &#128245;",
            "Do 5 deep slow breaths right now &#129729;",
            "Listen to a calming song &#127925;",
        ],
        "today": [
            "Take at least 2 proper breaks",
            "Avoid screens 30 mins before bed",
            "Write down 3 things you're grateful for",
        ],
        "this_week": [
            "Start a daily 10-minute walk",
            "Make a simple to-do list each morning",
            "Increase your water intake",
        ],
    },
    "MODERATE": {
        "immediate": [
            "Stop and take 5 slow deep breaths &#129729;",
            "Put your phone down for 30 minutes &#128245;",
            "Eat something if you haven't yet &#127997;",
        ],
        "today": [
            "Talk to someone you trust &#129309;",
            "Write down what's bothering you ✍",
            "Do one calming activity - walk, music, or stretching",
        ],
        "this_week": [
            "Fix your sleep schedule &#128564;",
            "Reduce social media time significantly",
            "Try meditation or breathing exercises daily",
        ],
    },
    "HIGH": {
        "immediate": [
            "You are not alone - reach out to someone right now &#129309;",
            "Take slow deep breaths - 4 in, 4 hold, 4 out &#129729;",
            "Drink water and sit somewhere quiet &#128167;",
        ],
        "today": [
            "Simplify today - do only what's absolutely necessary",
            "Call or text one person you trust &#128222;",
            "Rest without guilt - you need it &#128719;",
        ],
        "this_week": [
            "Consider speaking with a counselor or therapist",
            "iCall Helpline: 9152987821 &#128222;",
            "Vandrevala Foundation: 1860-2662-345 (24/7) &#128222;",
        ],
    },
}

BREATHING_TECHNIQUES = {
    "LOW":      {"name": "Box Breathing",        "inhale": 4, "hold": 4, "exhale": 4, "hold2": 4, "rounds": 4},
    "MILD":     {"name": "4-7-8 Breathing",      "inhale": 4, "hold": 7, "exhale": 8, "hold2": 0, "rounds": 4},
    "MODERATE": {"name": "Deep Belly Breathing",  "inhale": 5, "hold": 2, "exhale": 7, "hold2": 0, "rounds": 5},
    "HIGH":     {"name": "5-4-3-2-1 Grounding",  "inhale": 6, "hold": 0, "exhale": 8, "hold2": 0, "rounds": 3},
}

GAMES = {
    "LOW":      "bubble_pop",
    "MILD":     "color_sort",
    "MODERATE": "breathing_ball",
    "HIGH":     "tap_destroy",
}

AFFIRMATIONS = [
    "You are stronger than you think. &#128170;",
    "Every storm runs out of rain. &#9728;",
    "You've survived 100% of your worst days. &#127775;",
    "It's okay to not be okay sometimes. &#128153;",
    "Small steps forward are still steps forward. &#128694;",
    "You matter more than you know. ❤",
    "Rest is not giving up - it's recharging. &#128267;",
    "You don't have to have it all figured out. &#127807;",
    "One day at a time. You've got this. &#127749;",
    "Asking for help is a sign of strength. &#129309;",
]