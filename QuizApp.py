# ---------------------------------------------------------
# Challenge           : International Python Olympaid
# Name                : Reyansh Patel
# Age                 : 12 Years
# Project             : Modern Interactive Quiz App
# Programming Language: Python
# User interface      : Streamlit
# Key Features        : Logic/Register
#                       Leaderboard
#                       Timer
#                       Certificate
#                       Generated Questions
#                       Welcome Screen
# Key Logic             :
#                       Functions
#                       List, Dictionary
#                       If Condtions
#                       For Loops
#                       Advanced HTML
#                       Many varibles from st.session_state
#                       JSON file for storing credentials
# ---------------------------------------------------------
import streamlit as st
import json
import random
import os
from math import gcd
from PIL import Image
import pandas as pd
import time
import base64

ACCOUNTS_FILE = "accounts.json"

# Create file if missing
if not os.path.exists(ACCOUNTS_FILE):
    with open(ACCOUNTS_FILE, "w", encoding="utf-8") as f:
        json.dump([], f)       

def load_accounts():
    with open(ACCOUNTS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_accounts(data):
    with open(ACCOUNTS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)        

#Grade and subject dropdowns
grade_list = ["K","1","2","3","4","5","6","7","8","9","10","11","12"]
subject_list = ["Math", "ELA", "Science"]
# ---------------------------------------------------------
# Name: certifacate_popup
# Purpose: To Design and Code the Certifacate
# Logic: Used Advanced HTML to allow printing + signature
# ---------------------------------------------------------
@st.dialog(" ")
def certificate_popup():

    accounts = load_accounts()
    

    # --- CERTIFICATE (inside iframe) ---
    certificate_html = f"""
<style>
    @media print {{
        .no-print {{
            display: none !important;
        }}
    }}
</style>

<div style='text-align:center; padding:30px; border:4px solid #f2d16b;
            border-radius:16px; background-color:#0d0d0d; font-family:Georgia, serif;'>

    <!-- LOGO + TITLE SIDE BY SIDE -->
    <div style="
        align-items:center;
        justify-content:center;
    ">
        <img src="data:image/png;base64,{logo_base64}" 
             style="width:80px;">

        <h1 style='color:#f2d16b; font-size:38px; margin:0;'>
            Modern Academic Quiz App
        </h1>
    </div>

    <h2 style='color:#f2d16b; font-size:30px; margin-top:5px;'>
        Certificate of Achievement
    </h2>

    <p style='color:#f2d16b; font-size:20px;'>This certifies that</p>

    <h1 style='color:#f2d16b; font-size:40px;'>
        {st.session_state.user_data['first_name']} {st.session_state.user_data['last_name']}
    </h1>

    <p style='color:#f2d16b; font-size:18px;'>has successfully completed the</p>

    <h3 style='color:#f2d16b; font-size:26px;'>
        {st.session_state.subject} Quiz (Grade {st.session_state.grade})
    </h3>

    <p style='color:#f2d16b; font-size:22px;'>
        Score: <b>{st.session_state.score/10*100}%</b>
    </p>

    <!-- SIGNATURE BLOCK -->
    <div style='margin-top:40px; text-align:center;'>
        <div style="
            display:inline-block;
            border-bottom:2px solid #f2d16b;
            padding-bottom:0px;
            margin-bottom:4px;
        ">
            <span style='
                color:#f2d16b;
                font-size:32px;
                font-family:"Brush Script MT", cursive;
                position:relative;
                top:6px;
            '>
                Reyansh Patel
            </span>
        </div>

        <p style='color:#f2d16b; font-size:16px; margin-top:2px;'>
            CEO & Founder
        </p>
    </div>

    <button class="no-print" onclick="window.print()" style="
        margin-top:25px;
        background-color:#f2d16b;
        color:black;
        padding:12px 24px;
        border:none;
        border-radius:8px;
        font-size:18px;
        cursor:pointer;
    ">
        Print Certificate
    </button>

</div>
"""

    st.components.v1.html(certificate_html, height=1000)





# ---------------------------------------------------------
# HTML used to style and control the app's looks
# ---------------------------------------------------------
st.markdown("""
<style>

/* MAIN APP BACKGROUND */
[data-testid="stAppViewContainer"] {
    background-color: #87ceeb !important;
}

/* MAIN CONTENT BACKGROUND */
[data-testid="stAppViewContainer"] > .main {
    background-color: #87ceeb !important;
}

/* BLOCK CONTAINER */
.block-container {
    background-color: #87ceeb !important;
}

/* SIDEBAR BACKGROUND */
section[data-testid="stSidebar"] {
    background-color: #87ceeb !important;
    border-right: 2px solid #0055aa;
}



/* GLOBAL TEXT COLOR (except feedback box) */
body h1:not(.feedback-box *),
body h2:not(.feedback-box *),
body h3:not(.feedback-box *),
body p:not(.feedback-box *) {
    color: #0055aa !important;
}

body label:not(.feedback-box *),
body li:not(.feedback-box *) {
    color: #0055aa !important;
}

/* REMOVE STREAMLIT HEADER */
header[data-testid="stHeader"] {
    background-color: transparent !important;
    box-shadow: none !important;
    height: 0px !important;
}
header[data-testid="stHeader"] > div {
    background-color: transparent !important;
    box-shadow: none !important;
}

/* INPUTS */
[data-testid="stTextInput"] > div > div,
[data-testid="stRadio"] > div,
[data-testid="stSelectbox"] > div > div {
    background-color: transparent !important;
    border: 2px solid #0055aa !important;
    color: #0055aa !important;
}

/* DIALOG STYLING */
[data-testid="stDialog"] > div {
    color: #ffffff !important;
    border-radius: 12px !important;
    padding: 20px !important;
    box-shadow: 0px 0px 20px rgba(0,0,0,0.4) !important;
}

/* DIALOG TEXT */
[data-testid="stDialog"] p,
[data-testid="stDialog"] span,
[data-testid="stDialog"] div {
    color: white !important;
}

/* BUTTONS */
div.stButton > button {
    background-color: #0055aa !important;
    color: white !important;
    border: 2px solid #0055aa !important;
    padding: 10px 20px;
    border-radius: 8px;
    transition: 0.3s;
    font-size: 20px;
}

/* FIX BUTTON TEXT */
div.stButton > button * {
    color: white !important;
}

/* BUTTON HOVER */
div.stButton > button:hover {
    /* background-color: white !important; */
    color: #0055aa !important;
    border: 2px solid #0055aa !important;
    transform: scale(1.08);
}

/* HEADERS */
h3 {
    color: #0055aa !important;
}

/* QUESTION BOXES */
.question-box {
    padding: 15px;
    border-radius: 10px;
    background-color: #87ceeb;
    margin-bottom: 20px;
}

/* SCORE BADGE */
.score-badge {
    position: fixed;
    top: 50px;
    right: 24px;
    background-color: #0055aa;
    border: 2px solid #87ceeb;
    color: #87ceeb !important;
    padding: 8px 18px;
    border-radius: 30px;
    font-size: 18px;
    font-weight: bold;
    z-index: 9999;
}

/* ALLOW FEEDBACK BOX TO KEEP ITS OWN COLORS */
.feedback-box * {
    color: inherit !important;
}

.timer-box * {
    color: inherit !important;
}

/* DISABLED BUTTONS */
button[disabled] {
    opacity: 0.4 !important;
    cursor: not-allowed !important;
}

/* REMOVE RADIO BUTTON FOCUS OUTLINE */
[data-testid="stRadio"] > div:focus,
[data-testid="stRadio"] > div:focus-visible,
[data-testid="stRadio"] > div:focus-within {
    outline: none !important;
    box-shadow: none !important;
}
[data-testid="stRadio"] div[role="radiogroup"] {
    outline: none !important;
    box-shadow: none !important;
    background: transparent !important;
    border: none !important;
}

/* REMOVE HOVER RECTANGLE */
[data-testid="stRadio"] label:hover {
    background-color: transparent !important;
    box-shadow: none !important;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# Name: get_grade_band
# Purpose: To Find the correct group for a grade
# Logic: Used if/Elif and If/Else blocks to find the correct group.
# ---------------------------------------------------------
def get_grade_band(grade):
    if grade == "K":
        g = 0
    else:
        g = int(grade)

    if g <= 3:
        return "A"
    elif g <= 6:
        return "B"
    elif g <= 9:
        return "C"
    else:
        return "D"

    
# ---------------------------------------------------------
# Name: generate_question
# Purpose: To generate the quiz questions
# Logic: Used If/Elif and Random module to select random skills
# ---------------------------------------------------------
def generate_question(standard):
    grade = standard["grade"]
    subject = standard["subject"]
    band = get_grade_band(grade)

    # ---------------------------------------------------------
    # MATH (Smart + Fun)
    # ---------------------------------------------------------
    if subject == "Math":

        # -------------------------
        # Group A (K–3)
        # -------------------------
        if band == "A":
            skill = random.choice(["add", "subtract", "compare", "story"])

            if skill == "add":
                a, b = random.randint(1, 20), random.randint(1, 20)
                question = f"What is {a} + {b}?"
                correct = a + b
                wrong = [correct + 2, correct - 2, correct + 5]

            elif skill == "subtract":
                a, b = random.randint(10, 30), random.randint(1, 10)
                question = f"What is {a} - {b}?"
                correct = a - b
                wrong = [correct + 3, correct - 3, correct + 6]

            elif skill == "compare":
                a, b = random.randint(1, 50), random.randint(1, 50)
                question = f"Which number is the greatest?"
                correct = max(a, b)
                wrong = [min(a, b), random.randint(0, max(a, b)-1), correct - 10]
                options = [a, b, wrong[1], wrong[2]]
                random.shuffle(options)
                return question, options, correct

            else:  
                apples = random.randint(5, 15)
                eaten = random.randint(1, apples - 1)
                question = f"Reyansh has {apples} apples and eats {eaten}. How many are left?"
                correct = apples - eaten
                wrong = [correct + 3, correct - 3, apples + eaten]

            options = wrong + [correct]
            random.shuffle(options)
            return question, options, correct

        # -------------------------
        # Group B (4–6)
        # -------------------------
        if band == "B":
            skill = random.choice(["multiply", "divide", "fraction", "area", "story"])

            if skill == "multiply":
                a, b = random.randint(2, 12), random.randint(2, 12)
                question = f"What is {a} × {b}?"
                correct = a * b
                wrong = [correct + 12, correct - 12, a * (b + 1)]

            elif skill == "divide":
                b = random.randint(2, 12)
                correct = random.randint(2, 12)
                a = b * correct
                question = f"What is {a} ÷ {b}?"
                wrong = [correct + 2, correct - 2, correct + 5]

            elif skill == "fraction":
                a, b = random.randint(1, 8), random.randint(1, 8)
                g = gcd(a, b)
                question = f"Simplify the fraction {a}/{b}"
                correct = f"{a//g}/{b//g}"
                wrong = [f"{a}/{b}", f"{a*2}/{b*2}", f"{max(1,a//2)}/{max(1,b//2)}"]

            elif skill == "area":
                w, h = random.randint(3, 12), random.randint(3, 12)
                question = f"What is the area of a rectangle with width {w} and height {h}?"
                correct = w * h
                wrong = [correct + 10, correct - 10, w + h]

            else:  
                cookies = random.randint(10, 40)
                friends = random.randint(2, 6)
                question = f"Amit has {cookies} cookies and shares them equally among {friends} friends. How many cookies does each friend get?"
                correct = cookies // friends
                wrong = [correct + 2, correct - 2, cookies - correct]

            options = wrong + [correct]
            random.shuffle(options)
            return question, options, correct

        # -------------------------
        # Group C (7–9)
        # -------------------------
        if band == "C":
            skill = random.choice(["equation", "ratio", "percent", "geometry", "story"])

            if skill == "equation":
                x = random.randint(1, 20)
                a = random.randint(1, 10)
                question = f"Solve for x: x + {a} = {x + a}"
                correct = x
                wrong = [x + 2, x - 2, x + 5]

            elif skill == "ratio":
                a, b = random.randint(2, 12), random.randint(2, 12)
                g = gcd(a, b)
                question = f"Simplify the ratio {a}:{b}"
                correct = f"{a//g}:{b//g}"
                wrong = ["1:1", f"{a}:{b}", f"{max(1,a//2)}:{max(1,b//2)}"]

            elif skill == "percent":
                base = random.randint(50, 200)
                pct = random.choice([10, 20, 25, 50])
                question = f"What is {pct}% of {base}?"
                correct = base * pct // 100
                wrong = [correct + 10, correct - 10, base - correct]

            elif skill == "geometry":
                s = random.randint(3, 12)
                question = f"What is the perimeter of a square with side length {s}?"
                correct = 4 * s
                wrong = [correct + 8, correct - 8, s * 3]

            else: 
                speed = random.randint(20, 60)
                time = random.randint(1, 5)
                question = f"A car travels at {speed} mph for {time} hours. How far does it go?"
                correct = speed * time
                wrong = [correct + 20, correct - 20, speed + time]

            options = wrong + [correct]
            random.shuffle(options)
            return question, options, correct

        # -------------------------
        # Group D (10–12)
        # -------------------------
        if band == "D":
            skill = random.choice(["solve_ax_b", "quadratic", "system", "exponent"])

            if skill == "solve_ax_b":
                a = random.randint(2, 10)
                x = random.randint(2, 10)
                b = random.randint(1, 10)
                question = f"Solve: {a}x + {b} = {a*x + b}"
                correct = x
                wrong = [x + 3, x - 3, x + 5]

            elif skill == "quadratic":
                x = random.randint(1, 10)
                question = f"Solve: (x - {x})² = 0"
                correct = x
                wrong = [x + 2, x - 2, x + 5]

            elif skill == "system":
                x = random.randint(1, 10)
                y = random.randint(1, 10)
                question = f"Solve the system:\n  x + y = {x+y}\n  x - y = {x-y}"
                correct = f"x={x}, y={y}"
                wrong = [f"x={x+1}, y={y}", f"x={x}, y={y+1}", f"x={x-1}, y={y-1}"]

            else:  
                a = random.randint(2, 5)
                b = random.randint(2, 4)
                question = f"What is {a}^{b}?"
                correct = a ** b
                wrong = [correct + 5, correct - 5, a * b]

            options = wrong + [correct]
            random.shuffle(options)
            return question, options, correct

    # ---------------------------------------------------------
    # ELA (Smart + Fun)
    # ---------------------------------------------------------
    if subject == "ELA":

        # -------------------------
        # Group A (K–3)
        # -------------------------
        if band == "A":
            skill = random.choice([
                "spelling", "rhyme", "fill_blank", "short_read",
                "beginning_sound", "ending_sound", "plural_word",
                "match_word", "choose_adjective", "choose_verb"
            ])

            theme = random.choice([
                "space", "animals", "sports", "school", "weather",
                "food", "music", "nature", "robots", "fantasy"
            ])

            # SPELLING
            if skill == "spelling":
                words = ["cat", "dog", "sun", "hat", "fish", "tree", "frog", "book", "star", "milk"]
                correct = random.choice(words)
                wrong = [
                    correct + random.choice(["e", "s", "k"]),
                    correct[:-1] + random.choice(["p", "t", "g"]) if len(correct) > 2 else correct + "t",
                    "".join(random.sample(correct, len(correct)))
                ]
                question = f"[{theme.upper()} THEME]\nWhich word is spelled correctly?"

            # RHYME
            elif skill == "rhyme":
                base = random.choice(["cat", "log", "sun", "ball", "talk", "chair", "book", "star"])
                rhymes = {
                    "cat": ["hat", "bat", "mat"],
                    "log": ["dog", "fog", "hog"],
                    "sun": ["fun", "run", "bun"],
                    "ball": ["tall", "call", "wall"],
                    "talk": ["walk", "chalk", "yolk"],
                    "chair": ["bear", "fair", "hair"],
                    "book": ["look", "cook", "hook"],
                    "star": ["car", "far", "jar"]
                }
                correct = random.choice(rhymes[base])
                wrong = random.sample(["cup", "tree", "chair", "shoe", "grass", "pencil"], 3)
                question = f"[{theme.upper()} THEME]\nWhich word rhymes with '{base}'?"

            # FILL IN THE BLANK
            elif skill == "fill_blank":
                topics = {
                    "sun": "is shining in the sky",
                    "animal": "is hunting for food",
                    "clown": "is making people laugh",
                    "teacher": "is writing on the board",
                    "baby": "is learning to walk",
                    "robot": "is moving its arms"
                }
                correct, phrase = random.choice(list(topics.items()))
                sentence = f"The ___ {phrase}."
                wrong = random.sample([w for w in topics.keys() if w != correct], 3)
                question = f"[{theme.upper()} THEME]\nFill in the blank:\n\n\"{sentence}\""

            # SHORT READING
            elif skill == "short_read":
                actions = [
                    "to the park", "to the mall", "to dance", "to a fun movie",
                    "to the playground", "to visit grandma", "to the zoo"
                ]
                action = random.choice(actions)
                question = (
                    f"[{theme.upper()} THEME]\n"
                    f"Read the sentence:\n\n"
                    f"\"Reyansh ran {action} with his dog.\"\n\n"
                    "Where did Reyansh go?"
                )
                correct = action
                wrong = random.sample(
                    ["to the store", "to school", "to the beach", "to the library", "to the pool"],
                    3
                )

            # BEGINNING SOUND
            elif skill == "beginning_sound":
                word = random.choice(["cat", "dog", "sun", "fish", "ball"])
                correct = word[0]
                letters = list("abcdefghijklmnopqrstuvwxyz")
                letters.remove(correct)
                wrong = random.sample(letters, 3)
                question = f"[{theme.upper()} THEME]\nWhat is the beginning sound of '{word}'?"

            # ENDING SOUND
            elif skill == "ending_sound":
                word = random.choice(["cat", "dog", "sun", "book", "frog"])
                correct = word[-1]
                letters = list("abcdefghijklmnopqrstuvwxyz")
                letters.remove(correct)
                wrong = random.sample(letters, 3)
                question = f"[{theme.upper()} THEME]\nWhat is the ending sound of '{word}'?"

            # PLURAL WORD
            elif skill == "plural_word":
                base = random.choice(["cat", "dog", "car", "tree"])
                correct = base + "s"
                wrong = [base + "es", base + "ed", base + "ing"]
                question = f"[{theme.upper()} THEME]\nWhat is the plural of '{base}'?"

            # MATCH WORD TO CLUE
            elif skill == "match_word":
                items = {
                    "apple": "a fruit",
                    "car": "a vehicle",
                    "dog": "an animal",
                    "chair": "something you sit on"
                }
                correct, clue = random.choice(list(items.items()))
                wrong = random.sample([w for w in items.keys() if w != correct], 3)
                question = f"[{theme.upper()} THEME]\nWhich word matches this clue: '{clue}'?"

            # CHOOSE ADJECTIVE
            elif skill == "choose_adjective":
                correct = random.choice(["big", "small", "happy", "fast"])
                wrong = ["run", "jump", "cat"]
                question = f"[{theme.upper()} THEME]\nWhich word is an adjective?"

            # CHOOSE VERB
            else:  # choose_verb
                correct = random.choice(["run", "jump", "sleep", "eat"])
                wrong = ["blue", "happy", "cat"]
                question = f"[{theme.upper()} THEME]\nWhich word is a verb?"

            options = wrong + [correct]
            random.shuffle(options)
            return question, options, correct


            # -------------------------
            # Group B (4–6)
            # -------------------------
            if band == "B":
                skill = random.choice([
                    "grammar", "synonym", "antonym", "vocab", "short_para",
                    "homophone", "prefix", "suffix", "sentence_type",
                    "fig_basic", "context_clue"
                ])

                theme = random.choice([
                    "space", "animals", "sports", "school", "weather",
                    "food", "music", "nature", "robots", "fantasy"
                ])

                # GRAMMAR
                if skill == "grammar":
                    correct = "runs"
                    wrong = ["run", "ran", "running"]
                    question = f"[{theme.upper()} THEME]\nChoose the correct verb:\n\n\"The dog ___ fast.\""

                # SYNONYM
                elif skill == "synonym":
                    word = "happy"
                    correct = "joyful"
                    wrong = ["angry", "tired", "bored"]
                    question = f"[{theme.upper()} THEME]\nWhich word is a synonym of '{word}'?"

                # ANTONYM
                elif skill == "antonym":
                    word = "cold"
                    correct = "hot"
                    wrong = ["cool", "freezing", "chilly"]
                    question = f"[{theme.upper()} THEME]\nWhich word is an antonym of '{word}'?"

                # VOCAB MEANING
                elif skill == "vocab":
                    word = "brave"
                    correct = "not afraid to do something hard"
                    wrong = ["very tired", "always late", "likes to eat a lot"]
                    question = f"[{theme.upper()} THEME]\nWhat does the word '{word}' mean?"

                # SHORT PARAGRAPH
                elif skill == "short_para":
                    question = (
                        f"[{theme.upper()} THEME]\n"
                        "Read the paragraph:\n\n"
                        "\"Amit woke up early, packed his backpack, and walked to the bus stop. "
                        "He was excited for the first day of school.\"\n\n"
                        "Why was Amit excited?"
                    )
                    correct = "It was the first day of school"
                    wrong = ["It was his birthday", "He was going on vacation", "He got a new bike"]

                # HOMOPHONE
                elif skill == "homophone":
                    question = f"[{theme.upper()} THEME]\nWhich word fits the sentence:\n'I left ___ backpack at home.'"
                    correct = "my"
                    wrong = ["me", "mine", "I"]

                # PREFIX
                elif skill == "prefix":
                    question = f"[{theme.upper()} THEME]\nWhat does the prefix 'un-' mean?"
                    correct = "not"
                    wrong = ["very", "again", "before"]

                # SUFFIX
                elif skill == "suffix":
                    question = f"[{theme.upper()} THEME]\nWhat does the suffix '-ful' mean?"
                    correct = "full of"
                    wrong = ["without", "before", "small"]

                # SENTENCE TYPE
                elif skill == "sentence_type":
                    question = f"[{theme.upper()} THEME]\nWhat type of sentence is this:\n'Please close the door.'"
                    correct = "Imperative"
                    wrong = ["Declarative", "Interrogative", "Exclamatory"]

                # BASIC FIGURATIVE LANGUAGE
                elif skill == "fig_basic":
                    question = f"[{theme.upper()} THEME]\nWhat figurative language is this:\n'He is as fast as a cheetah.'"
                    correct = "Simile"
                    wrong = ["Metaphor", "Hyperbole", "Personification"]

                # CONTEXT CLUE
                else:  # context_clue
                    question = (
                        f"[{theme.upper()} THEME]\n"
                        "In the sentence, 'The tiny kitten curled up in my hand,' "
                        "what does 'tiny' mean?"
                    )
                    correct = "Very small"
                    wrong = ["Very loud", "Very fast", "Very angry"]

                options = wrong + [correct]
                random.shuffle(options)
                return question, options, correct

        # -------------------------
        # Group C (7–9)
        # -------------------------
        if band == "C":
            skill = random.choice([
                "main_idea", "tone", "purpose", "context",
                "text_structure", "pov", "fig_inter",
                "connotation", "claim", "inference_multi"
            ])

            theme = random.choice([
                "space", "animals", "sports", "school", "weather",
                "food", "music", "nature", "robots", "fantasy"
            ])

            # MAIN IDEA
            if skill == "main_idea":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "A paragraph explains how recycling helps reduce waste, save energy, "
                    "and protect the environment.\n\n"
                    "What is the main idea?"
                )
                correct = "Recycling helps protect the environment"
                wrong = [
                    "Recycling is too difficult",
                    "Only factories should recycle",
                    "People should throw away more trash"
                ]

            # TONE
            elif skill == "tone":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "\"The dark clouds crawled across the sky as the wind howled.\"\n\n"
                    "What is the tone?"
                )
                correct = "Ominous"
                wrong = ["Joyful", "Confused", "Excited"]

            # AUTHOR'S PURPOSE
            elif skill == "purpose":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "An article explains how to build a birdhouse step by step.\n\n"
                    "What is the author's purpose?"
                )
                correct = "To teach the reader how to do something"
                wrong = ["To entertain", "To persuade", "To describe a character"]

            # CONTEXT CLUE
            elif skill == "context":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "In the sentence, \"After the long hike, they were exhausted,\" "
                    "what does 'exhausted' mean?"
                )
                correct = "Very tired"
                wrong = ["Very hungry", "Very excited", "Very angry"]

            # TEXT STRUCTURE
            elif skill == "text_structure":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "Which text structure compares two things?"
                )
                correct = "Compare and contrast"
                wrong = ["Cause and effect", "Sequence", "Problem and solution"]

            # POINT OF VIEW
            elif skill == "pov":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "What point of view uses 'he' and 'she'?"
                )
                correct = "Third person"
                wrong = ["First person", "Second person", "Omniscient"]

            # FIGURATIVE LANGUAGE (Intermediate)
            elif skill == "fig_inter":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "What device is used: \"The classroom was a zoo.\""
                )
                correct = "Metaphor"
                wrong = ["Simile", "Hyperbole", "Alliteration"]

            # CONNOTATION
            elif skill == "connotation":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "Which word has a positive connotation?"
                )
                correct = "Energetic"
                wrong = ["Hyper", "Nosy", "Pushy"]

            # CLAIM VS EVIDENCE
            elif skill == "claim":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "Which is evidence?\n"
                    "\"Studies show students learn better with more sleep.\""
                )
                correct = "Studies show students learn better with sleep"
                wrong = ["Kids should sleep more", "Sleep is important", "Sleep helps"]

            # MULTI-SENTENCE INFERENCE
            else:  # inference_multi
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "A student yawns, rubs their eyes, and keeps checking the clock.\n\n"
                    "What can you infer?"
                )
                correct = "They are tired"
                wrong = ["They are hungry", "They are angry", "They are excited"]

            options = wrong + [correct]
            random.shuffle(options)
            return question, options, correct


        # -------------------------
        # Group D (10–12)
        # -------------------------
        if band == "D":
            skill = random.choice([
                "theme", "device", "motivation", "inference",
                "rhetoric", "irony", "symbolism",
                "theme_adv", "argument", "diction"
            ])

            theme = random.choice([
                "space", "animals", "sports", "school", "weather",
                "food", "music", "nature", "robots", "fantasy"
            ])

            # THEME (basic)
            if skill == "theme":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "A character keeps helping others even when it's difficult.\n\n"
                    "What is a possible theme?"
                )
                correct = "Kindness is important"
                wrong = ["Money matters most", "People never change", "It's better to be alone"]

            # LITERARY DEVICE
            elif skill == "device":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "In the sentence, \"The wind whispered through the trees,\" "
                    "which device is used?"
                )
                correct = "Personification"
                wrong = ["Metaphor", "Hyperbole", "Alliteration"]

            # MOTIVATION
            elif skill == "motivation":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "A student studies late every night because they want to get into a good college.\n\n"
                    "What is their motivation?"
                )
                correct = "They want to get into a good college"
                wrong = ["They like staying up late", "They want to skip school", "They are bored"]

            # INFERENCE
            elif skill == "inference":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "A student walks into class with wet hair and a dripping umbrella.\n\n"
                    "What can you infer?"
                )
                correct = "It is raining outside"
                wrong = ["It is hot outside", "It is snowing", "It is nighttime"]

            # RHETORICAL APPEALS
            elif skill == "rhetoric":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "Which rhetorical appeal uses logic and facts?"
                )
                correct = "Logos"
                wrong = ["Ethos", "Pathos", "Kairos"]

            # IRONY
            elif skill == "irony":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "What type of irony is when the audience knows something the character doesn't?"
                )
                correct = "Dramatic irony"
                wrong = ["Situational irony", "Verbal irony", "Sarcasm"]

            # SYMBOLISM
            elif skill == "symbolism":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "A dove often symbolizes what?"
                )
                correct = "Peace"
                wrong = ["Anger", "Fear", "Strength"]

            # ADVANCED THEME
            elif skill == "theme_adv":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "What theme fits a story where ambition destroys relationships?"
                )
                correct = "Ambition can be destructive"
                wrong = ["Love conquers all", "Hard work pays off", "Family is everything"]

            # ARGUMENT STRENGTH
            elif skill == "argument":
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "Which is the strongest evidence?"
                )
                correct = "A peer-reviewed scientific study"
                wrong = ["A personal story", "A friend's opinion", "A social media post"]

            # DICTION
            else:  # diction
                question = (
                    f"[{theme.upper()} THEME]\n"
                    "What does formal diction mean?"
                )
                correct = "Using sophisticated, professional language"
                wrong = ["Using slang", "Using simple words", "Using jokes"]

            options = wrong + [correct]
            random.shuffle(options)
            return question, options, correct


    # ---------------------------------------------------------
    # SCIENCE (Smart + Fun)
    # ---------------------------------------------------------
    if subject == "Science":

        # -------------------------
        # Group A (K–3)
        # -------------------------
        if band == "A":
            skill = random.choice([
                "needs", "living", "senses", "weather",
                "animal_habitat", "plant_parts", "push_pull", "day_night"
            ])

            if skill == "needs":
                question = "What do plants need to grow?"
                correct = "Sunlight, water, and air"
                wrong = ["Only darkness", "Only soil", "Only rocks"]

            elif skill == "living":
                question = "Which of these is a living thing?"
                correct = "A tree"
                wrong = ["A rock", "A toy car", "A pencil"]

            elif skill == "senses":
                sense = random.choice(["see", "hear", "smell", "taste", "touch"])
                body = {
                    "see": "eyes",
                    "hear": "ears",
                    "smell": "nose",
                    "taste": "tongue",
                    "touch": "skin"
                }
                question = f"Which body part do you use to {sense}?"
                correct = body[sense]
                wrong = [f"{sense}", f"{sense}", f"{sense}"]

            elif skill == "weather":
                question = "What tool measures temperature?"
                correct = "Thermometer"
                wrong = ["Ruler", "Clock", "Scale"]

            elif skill == "animal_habitat":
                animal = random.choice(["fish", "frog", "bear", "camel"])
                habitats = {
                    "fish": "water",
                    "frog": "pond",
                    "bear": "forest",
                    "camel": "desert"
                }
                question = f"Where does a {animal} live?"
                correct = habitats[animal]
                wrong = ["Sky", "Snow", "City"]

            elif skill == "plant_parts":
                part = random.choice(["roots", "stem", "leaves"])
                uses = {
                    "roots": "Take in water",
                    "stem": "Hold the plant up",
                    "leaves": "Make food"
                }
                question = f"What do the {part} of a plant do?"
                correct = uses[part]
                wrong = ["Make noise", "Help it walk", "Glow in the dark"]

            elif skill == "push_pull":
                question = "Pushing and pulling are types of what?"
                correct = "Forces"
                wrong = ["Colors", "Sounds", "Shapes"]

            else:  
                question = "Why do we have day and night?"
                correct = "Earth spins on its axis"
                wrong = ["The moon blocks the sun", "The sun turns off", "Clouds cover the sky"]

            options = wrong + [correct]
            random.shuffle(options)
            return question, options, correct

        # -------------------------
        # Group B (4–6)
        # -------------------------
        if band == "B":
            skill = random.choice([
                "states", "energy", "ecosystem", "space", "machines",
                "food_chain", "evaporation", "magnet", "friction", "adaptation"
            ])

            if skill == "states":
                question = "Which is an example of water as a gas?"
                correct = "Steam"
                wrong = ["Ice", "Snow", "Rain"]

            elif skill == "energy":
                question = "What kind of energy does a moving object have?"
                correct = "Kinetic energy"
                wrong = ["Light energy", "Sound energy", "Stored energy"]

            elif skill == "ecosystem":
                question = "What do we call all living and nonliving things in an area?"
                correct = "Ecosystem"
                wrong = ["Galaxy", "Skeleton", "Habitat only"]

            elif skill == "space":
                planet = random.choice(["Mars", "Jupiter", "Venus"])
                facts = {
                    "Mars": "red planet",
                    "Jupiter": "largest planet",
                    "Venus": "hottest planet"
                }
                question = f"Which planet is known as the {facts[planet]}?"
                correct = planet
                wrong = ["Earth", "Neptune", "Mercury"]

            elif skill == "machines":
                question = "A ramp used to move boxes is an example of which simple machine?"
                correct = "Inclined plane"
                wrong = ["Lever", "Pulley", "Wheel and axle"]

            elif skill == "food_chain":
                question = "What do we call an animal that eats only plants?"
                correct = "Herbivore"
                wrong = ["Carnivore", "Omnivore", "Producer"]

            elif skill == "evaporation":
                question = "Evaporation happens when water turns into what?"
                correct = "Water vapor"
                wrong = ["Ice", "Clouds", "Rain"]

            elif skill == "magnet":
                question = "What material do magnets attract?"
                correct = "Iron"
                wrong = ["Plastic", "Wood", "Glass"]

            elif skill == "friction":
                question = "What force slows down moving objects?"
                correct = "Friction"
                wrong = ["Gravity", "Heat", "Electricity"]

            else:  
                question = "A camel's hump helps it survive by storing what?"
                correct = "Fat"
                wrong = ["Water", "Air", "Food"]

            options = wrong + [correct]
            random.shuffle(options)
            return question, options, correct

        # -------------------------
        # Group C (7–9)
        # -------------------------
        if band == "C":
            skill = random.choice([
                "cell", "genetics", "chem", "motion", "earth",
                "density", "photosynthesis", "circulatory", "atoms", "heat_transfer"
            ])

            if skill == "cell":
                question = "What is the smallest unit of life?"
                correct = "Cell"
                wrong = ["Atom", "Organ", "Tissue"]

            elif skill == "genetics":
                question = "What carries genetic information?"
                correct = "DNA"
                wrong = ["Protein", "Water", "Glucose"]

            elif skill == "chem":
                question = "What do we call a substance made of only one type of atom?"
                correct = "Element"
                wrong = ["Mixture", "Solution", "Compound"]

            elif skill == "motion":
                question = "Speed is calculated by dividing distance by what?"
                correct = "Time"
                wrong = ["Mass", "Force", "Energy"]

            elif skill == "earth":
                question = "What layer of Earth do we live on?"
                correct = "Crust"
                wrong = ["Mantle", "Outer core", "Inner core"]

            elif skill == "density":
                question = "Objects with higher density than water will do what?"
                correct = "Sink"
                wrong = ["Float", "Evaporate", "Glow"]

            elif skill == "photosynthesis":
                question = "What gas do plants take in for photosynthesis?"
                correct = "Carbon dioxide"
                wrong = ["Oxygen", "Nitrogen", "Hydrogen"]

            elif skill == "circulatory":
                question = "What organ pumps blood through the body?"
                correct = "Heart"
                wrong = ["Lungs", "Brain", "Stomach"]

            elif skill == "atoms":
                question = "What charge does an electron have?"
                correct = "Negative"
                wrong = ["Positive", "Neutral", "No charge"]

            else:  
                question = "Heat transfer through direct contact is called what?"
                correct = "Conduction"
                wrong = ["Convection", "Radiation", "Reflection"]

            options = wrong + [correct]
            random.shuffle(options)
            return question, options, correct

        # -------------------------
        # Group D (10–12)
        # -------------------------
        if band == "D":
            skill = random.choice([
                "newton", "evolution", "electric", "atom", "climate",
                "bonding", "acid_base", "momentum", "genetics_adv", "waves"
            ])

            if skill == "newton":
                question = "Newton's Second Law states that force equals mass times what?"
                correct = "Acceleration"
                wrong = ["Velocity", "Distance", "Energy"]

            elif skill == "evolution":
                question = "What mechanism drives evolution?"
                correct = "Natural selection"
                wrong = ["Evaporation", "Photosynthesis", "Condensation"]

            elif skill == "electric":
                question = "What particle has a negative charge?"
                correct = "Electron"
                wrong = ["Proton", "Neutron", "Nucleus"]

            elif skill == "atom":
                question = "What is the center of an atom called?"
                correct = "Nucleus"
                wrong = ["Shell", "Orbit", "Core only"]

            elif skill == "climate":
                question = "Which gas is a major contributor to the greenhouse effect?"
                correct = "Carbon dioxide"
                wrong = ["Oxygen", "Nitrogen", "Helium"]

            elif skill == "bonding":
                question = "What type of bond involves sharing electrons?"
                correct = "Covalent bond"
                wrong = ["Ionic bond", "Metallic bond", "Hydrogen bond"]

            elif skill == "acid_base":
                question = "A substance with pH 2 is considered what?"
                correct = "Strong acid"
                wrong = ["Weak acid", "Neutral", "Base"]

            elif skill == "momentum":
                question = "Momentum is equal to mass times what?"
                correct = "Velocity"
                wrong = ["Acceleration", "Force", "Energy"]

            elif skill == "genetics_adv":
                question = "What do we call different versions of a gene?"
                correct = "Alleles"
                wrong = ["Chromosomes", "Proteins", "Traits"]

            else:  
                question = "The distance between two wave crests is called what?"
                correct = "Wavelength"
                wrong = ["Amplitude", "Frequency", "Speed"]

            options = wrong + [correct]
            random.shuffle(options)
            return question, options, correct


    # ---------------------------------------------------------
    # Return questions
    # ---------------------------------------------------------
    return "Unknown question", ["A", "B", "C", "D"], "A"


# ---------------------------------------------------------
# Name: init_state
# Purpose: Set up all major varibles
# Logic: Looped throuhg all Varibales and created them if not exist(if condtion)
# ---------------------------------------------------------
def init_state():
    defaults = {
        "screen": "welcome",
        "first_name": "",
        "last_name": "",
        "grade": "",
        "subject": "",
        "questions": [],
        "index": 0,
        "score": 0,
        "start": True,
        "last_correct": None,
        "logged_in": False,
        "top": 90,
        "usernames": {},
        "leaderboard": [],
        "score_added": False
        
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ---------------------------------------------------------
# Name: get_base64_image
# Purpose: Load App logo + encode it inot Base 64 -> decode to UTF-8
# Logic: Uses with + open keyword and base64 module to encode/decode
# ---------------------------------------------------------
def get_base64_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()
    
# ---------------------------------------------------------
# Names: username_taken_popup, show_popup, Registration_popup 
# Purpose: Provide popups for different situations
# Logic: Uses if and st.write to write the message.
# ---------------------------------------------------------
@st.dialog("Username Already Taken")
def username_taken_popup():
    st.write("That username is already in use. Please choose another one.")
    if st.button("OK"):
        st.rerun() 

@st.dialog("Missing Information")
def show_popup():
    st.write("Please fill out ALL fields before submitting the form.")
    if st.button("OK"):
        st.rerun()

@st.dialog("Registration Complete")
def Registration_popup():
    st.write("Account created successfully!")
    if st.button("OK"):
        st.session_state.auth_mode = "login"
        st.rerun()
    

logo_path = r"C:\Users\amitm\OneDrive\Documents\Reyansh\Python Scripts\Quiz\Logo.png"
logo_base64 = get_base64_image(logo_path)

st.markdown(
    f"""
    <div style='text-align: right;'>
        <img src="data:image/png;base64,{logo_base64}" 
             width="80"
             style="position: relative; top: {st.session_state.top}px;">
    </div>
    """,
    unsafe_allow_html=True
)

# ---------------------------------------------------------
# Name: Sidebar start screen
# Purpose: To have a start screen with two buttons(Login and Register)
# Logic: Uses Streamlit Buttons and auth_mode varible
# ---------------------------------------------------------
with st.sidebar:
    if not st.session_state.logged_in:
        
        st.markdown("<h2 style='text-align:center;'>Account</h2>", unsafe_allow_html=True)

        if "auth_mode" not in st.session_state:
            st.session_state.auth_mode = " "   

        colA, colB = st.columns(2)
        with colA:
            if st.button("Register"):
                st.session_state.auth_mode = "register"
                st.rerun()
        with colB:
            if st.button("Log In"):
                st.session_state.auth_mode = "login"
                st.rerun()

        # ---------------------------
        # Name: Sign In Form
        # Purpose: A form to Log into app
        # Logic: Uses loop and if to compare username and password
        # ---------------------------
        if st.session_state.auth_mode == "login":
            st.title("Login")


            username = st.text_input("Username")
            password = st.text_input("Password", type="password")

            if st.button("Login"):
                accounts = load_accounts()

                user = next(
                    (a for a in accounts if a["username"] == username and a["password"] == password),
                    None
                )

                if user is None:
                    st.error("Invalid username or password.")
                else:
                    st.session_state.logged_in = True
                    st.session_state.username = user["username"]
                    st.session_state.user_data = user
                    st.session_state.start = False
                    st.rerun()

           
                             
                        


        # ---------------------------
        # Name: Registration Form
        # Purpose: To have a form to register
        # Logic: Uses if and calls popup function if neccesary
        # Appends many vairbles to JSON storage
        # ---------------------------
        if st.session_state.auth_mode == "register":
            st.title("Create an Account")
        
            st.session_state.first_name = st.text_input("First Name")
            st.session_state.last_name = st.text_input("Last Name")
            username = st.text_input("Choose a username")
            password = st.text_input("Choose a password", type="password")
            registration = [
            st.session_state.first_name,
            st.session_state.last_name,
            username,
            password
            ]


            if st.button("Create Account"):
                if not(all(registration)):    
                     show_popup()
                else:
                    accounts = load_accounts()

                    # Check if username already exists
                    if any(a["username"] == username for a in accounts):
                        username_taken_popup()
                    else:
                        accounts.append({
                            "username": username,
                            "password": password,
                            "first_name": st.session_state.first_name,
                            "last_name": st.session_state.last_name,
                            "grade": "",
                            "total_score": 0,
                            "plays": 0,
                            "subjects": {}
                        })

                        save_accounts(accounts)

                        Registration_popup()
                   
    elif st.session_state.logged_in:
        with st.sidebar:
            
            st.markdown(f"<h3 style='text-align:center; color:#0055aa;'>User Logged In: {st.session_state.username}</h3>",
                        unsafe_allow_html=True)
            if st.button("Log Out"):
                st.session_state.start = True
                st.session_state.logged_in = False
                st.session_state.auth_mode = " "
                st.rerun()    

# ---------------------------------------------------------
# Name: Welcome Screen(About us)
# Purpose: To have a place to put the "About Us"
# Logic: used st.markdown to stylize the box. Use top varible to place logo.
# ---------------------------------------------------------
if st.session_state.screen == "welcome":
    st.session_state.top = 90

    st.markdown(
        "<h1 style='text-align:center;'>Modern Academic Quiz App</h1>",
        unsafe_allow_html=True
    )

    if st.session_state.start:
        st.markdown("""
            <div style='border: 2px solid #76bdeb; padding: 20px; border-radius: 10px; background-color:#76bdeb; margin-bottom:20px;'>
                <p style='color:#0055aa; font-size:18px;'>
                    This app was created by <b>Reyansh Patel</b>, a solo developer who loves making learning fun.
                    I built this quiz to help kids practice skills in a cool, modern, and exciting way.
                    You’ll get fun questions, helpful feedback, and a smooth experience from start to finish.
                    I hope you enjoy playing and learning with it as much as I enjoyed creating it.
                </p>
            </div>
        """, unsafe_allow_html=True)

    # ---------------------------------------------------------
    # Name: Welcome Screen(Welcoming User)
    # Purpose: To have a place to put all major buttons/features
    #  and Quiz instructions
    # Logic: used st.button for buttons. Set mnay varibles before quiz.
    # Used loop to filter out Grade/Subject and generate questions.
    # ---------------------------------------------------------
    else:
        accounts = load_accounts()
        st.markdown(
        f"<h3 style='text-align:center;'>Welcome {st.session_state.user_data['first_name']} {st.session_state.user_data['last_name']}!</h3>",
        unsafe_allow_html=True
    )

        

        st.session_state.grade = st.selectbox("Select Grade", grade_list)
        st.session_state.subject = st.selectbox("Select Subject", subject_list)
    

        if st.button("🏆", key="leaderboard_btn"):
            st.session_state.screen = "leaderboard"
            st.rerun()

    
        st.markdown("""
            <h3 style='color:#0055aa;'>Instructions</h3>
            <p style='font-size:18px; color:#0055aa;'>
                • There will be <b>10 questions</b> in this quiz.<br>
                • You get 20 seconds to answer each question.<br>
                • For each correct answer, you get 1 point and 0 points otherwise.<br>
                • Try your best and have fun!
            </p>
        """, unsafe_allow_html=True)

        if st.button("Start Quiz"):
            st.session_state.screen = "quiz"
            st.session_state.index = 0
            st.session_state.score = 0
            st.session_state.last_correct = None

            selected_subject = st.session_state.subject.strip().lower()
            filtered = [
                s for s in standards
                if s["grade"] == st.session_state.grade
                and s["subject"].strip().lower() == selected_subject
            ]

            st.session_state.questions = [random.choice(filtered) for _ in range(10)]
            st.rerun()



# ---------------------------------------------------------
# Used If Conditon to check if screen is quiz and
#  if you're not done with quiz.
# ---------------------------------------------------------
if st.session_state.screen == "quiz" and st.session_state.index < 10:
    st.session_state.top = 160
    st.session_state.score_added = False

    # ---------------------------------------------------------
    # Name: draw_timer_circle
    # Purpose: To set up and draw the time.
    # Logic: Used advacned HTML to style time and if to control timer color.
    # ---------------------------------------------------------
    def draw_timer_circle(seconds_left):
        total = 20
        percent = seconds_left / total
        circumference = 2 * 3.1416 * 30
        stroke_offset = circumference * (1 - percent)


        timer_color = "#ff0000" if seconds_left <= 6 else "#00ff00"

        svg = f"""
    <div class="timer-box" style="
    position:fixed;
    top:15px;
    right:25px;
    z-index:9999;
    text-align:center;
    color:{timer_color};
    ">
    <div style="text-align:center; margin-top:90px; margin-right:20px;">
        <svg width="70" height="70">
            <circle cx="35" cy="35" r="30" stroke="#333" stroke-width="6" fill="none"/>
            <circle cx="35" cy="35" r="30"
                stroke="{timer_color}"
                stroke-width="6"
                fill="none"
                stroke-dasharray="{circumference}"
                stroke-dashoffset="{stroke_offset}"
                stroke-linecap="round"
                transform="rotate(-90 35 35)"
                style="transition: stroke 0.3s ease;" 
            />
        </svg>
        <div style="font-size:20px; margin-top:4px; font-weight:bold;">
            {int(seconds_left)}s
        </div>
    </div>
</div>
"""

        return svg

    if st.button("Exit"):
        st.session_state.screen = "welcome"
        st.session_state.time_left = 20
        st.session_state.top = 90
        st.rerun()
    

    # ---------------------------------------------------------
    # Name: Quiz Screen + setup.
    # Purpose: To provide a functional quiz screen.
    # Logic: Used st.ratio to provide option buttons 
    #   And If condtions to reset timer, load questions, and define varibles at right time.
    # ---------------------------------------------------------
    questions = st.session_state.questions
    current_index = st.session_state.index
    current_standard = questions[current_index]

    # Load question if not already stored
    if f"options_{current_index}" not in st.session_state:
        q_text, options, correct = generate_question(current_standard)

        # Store EXACT raw values (int, float, str)
        st.session_state[f"qtext_{current_index}"] = q_text
        st.session_state[f"options_{current_index}"] = options
        st.session_state[f"correct_{current_index}"] = correct

    # Retrieve stored question
    q_text = st.session_state[f"qtext_{current_index}"]

    # Convert options to strings ONLY for display
    options = [str(o) for o in st.session_state[f"options_{current_index}"]]

    # Convert correct answer to string for comparison
    correct = str(st.session_state[f"correct_{current_index}"])


    # ---------------------------------------------------------
    # Score Badge + Question Header
    # ---------------------------------------------------------
    st.markdown(
        f"<div class='score-badge'>⭐ {st.session_state.score} / 10</div>",
        unsafe_allow_html=True
    )

    st.markdown("<h1 style='text-align:center;'>Modern Academic Quiz App</h1>", unsafe_allow_html=True)
    st.markdown(f"<h3>Question {current_index + 1} of 10</h3>", unsafe_allow_html=True)

    # ---------------------------------------------------------
    # Timer State + drawing Timer
    # ---------------------------------------------------------
    if "time_left" not in st.session_state:
        st.session_state.time_left = 20

    if "timer_running" not in st.session_state:
        st.session_state.timer_running = True

    if "timer_question" not in st.session_state:
        st.session_state.timer_question = current_index

    # Reset timer when question changes
    if st.session_state.timer_question != current_index:
        st.session_state.time_left = 20
        st.session_state.timer_running = True
        st.session_state.timer_question = current_index

    # Draw timer
    st.markdown(draw_timer_circle(st.session_state.time_left), unsafe_allow_html=True)


    st.markdown('<div class="question-box">', unsafe_allow_html=True)
    st.write(q_text)
    st.markdown('</div>', unsafe_allow_html=True)

    # ---------------------------------------------------------
    # Radio Options
    # ---------------------------------------------------------
    disabled = (st.session_state.last_correct is not None)

    choice = st.radio(
        "Choose one:",
        options,
        index=None,
        disabled=disabled,
        key=f"q{current_index}"
    )

    # ---------------------------------------------------------
    # Names: result, timeout_popup
    # Purpose: Too provide popups when a user does something.
    # Logic: Used If/Else for Correct/Incorrect, used st.button and st.dialog for popups.
    # ---------------------------------------------------------
    @st.dialog("Result:")
    def result(stat):
        if stat:
            st.markdown("<h3 style='text-align:center;'>Good Job! Your answer is correct</h3>", unsafe_allow_html=True)
        else:
            st.markdown("<h3 style='text-align:center;'>Sorry, your answer is incorrect</h3>", unsafe_allow_html=True)

        if st.button("OK", key=f"ok_{current_index}"):
            st.rerun()

    @st.dialog("Time's Up!")
    def timeout_popup():
        st.markdown("<h3 style='text-align:center;'>Oops! Time has run out.</h3>", unsafe_allow_html=True)
        st.markdown("<p style='text-align:center; color:#0055aa;'>Don't worry — try the next one!</p>", unsafe_allow_html=True)

        if st.button("OK", key=f"timeout_ok_{current_index}"):
            st.rerun()

    # ---------------------------------------------------------
    # Buttons(Submit and Next/Finish)
    # ---------------------------------------------------------
    col1, col2 = st.columns([1, 1])

    # ---------------------------------------------------------
    # Name: Submit Button
    # Purpose: To have a button to submit.
    # Logic: Uses If/Else to track if user selected answer, if got correct
    # Used last_correct varible to track if correct and timer_running varible.
    # ---------------------------------------------------------
    with col1:
        submit_disabled = (st.session_state.last_correct is not None)

        if st.button("Submit", key=f"submit_{current_index}", disabled=submit_disabled):
            if not choice:
                st.warning("Please select an answer before submitting.")
            else:
                st.session_state.last_correct = (choice == correct)
                st.session_state.timer_running = False

                if st.session_state.last_correct:
                    st.session_state.score += 1

                result(st.session_state.last_correct)

    # ---------------------------------------------------------
    # Name: Next/Finish Button
    # Purpose: To have a button to go Next or Finish Quiz.
    # Logic: Uses If/Else to track if user submitted answer, reset time_left var. to 20
    # Used del keyword to delete old question info. Index to track questions.
    # ---------------------------------------------------------
    with col2:
        if current_index < 9:
            if st.button("Next", key=f"next_{current_index}"):

                if st.session_state.last_correct is None:
                    st.warning("Please submit your answer before moving to the next question.")
                else:
                    st.session_state.last_correct = None

                    del st.session_state[f"qtext_{current_index}"]
                    del st.session_state[f"options_{current_index}"]
                    del st.session_state[f"correct_{current_index}"]

                    st.session_state.time_left = 20
                    st.session_state.timer_running = True

                    st.session_state.index += 1
                    st.rerun()

        else:
            if st.button("Finish", key="finish_quiz"):
                st.session_state.index = 10
                st.rerun()

    # ---------------------------------------------------------
    # Name: Timer Logic
    # Purpose: To manage the timer.
    # logic: used time_left varible to track time left, time module to control increments.
    # ---------------------------------------------------------
    if st.session_state.timer_running:

        if st.session_state.time_left > 0:
            time.sleep(0.05)
            st.session_state.time_left = round(st.session_state.time_left - 0.1, 1)
            st.rerun()

        else:
            st.session_state.last_correct = False
            st.session_state.timer_running = False
            st.session_state.time_left = 0
            timeout_popup()

elif st.session_state.index >= 10:

    accounts = load_accounts()

    username = st.session_state.username
    grade = st.session_state.grade
    subject = st.session_state.subject
    score = st.session_state.score
    name = st.session_state.first_name

    # Only save once
    if not st.session_state.get("score_added"):

        found = False

        for acc in accounts:
            if acc["username"] == username:

                # Ensure history exists
                acc.setdefault("history", [])

                # Save this quiz attempt
                acc["history"].append({
                    "grade": grade,
                    "subject": subject,
                    "score": score
                })

                # Recompute total score
                acc["total_score"] = sum(h["score"] for h in acc["history"])

                # Update grade (last played)
                acc["grade"] = grade

                found = True
                break

        # New user section if not found
        if not found:
            accounts.append({
                "username": username,
                "password": st.session_state.password,
                "grade": grade,
                "history": [
                    {"grade": grade, "subject": subject, "score": score}
                ],
                "total_score": score
            })

        save_accounts(accounts)
        st.session_state.score_added = True

    # Feedback logic
    if score > 10:
        score = 10

    if score == 10:
        feedback = f"🏆 PERFECT SCORE! Incredible work, {name}! You got every single question right!"
        feedback_color = "#f2d16b"

    elif score >= 8:
        feedback = f"🥇 Great job, {name}! You almost got a perfect score!"
        feedback_color = "#f2d16b"

    elif score >= 5:
        feedback = f"👍 Nice work, {name}! You scored {score}/10. Keep practicing!"
        feedback_color = "#a0c878"

    else:
        feedback = f"💪 Keep trying, {name}. You scored {score}/10. You’ll get better with practice!"
        feedback_color = "#e07070"

    # Show certificate only when score is greater than or equal to 8
    if score >= 8:
        certificate_popup()

    st.markdown(f"""
    <div class='feedback-box' style='
        text-align:center; 
        border: 2px solid {feedback_color};
        padding: 30px; 
        border-radius: 14px; 
        background-color: #0d0d0d; 
        margin-bottom: 24px;
        color: {feedback_color};'>

    <h2 style='color:{feedback_color};'>Quiz Complete!</h2>
    <h1 style='color:{feedback_color}; font-size:64px;'>{score} / 10</h1>
    <p style='color:{feedback_color}; font-size:20px;'>{feedback}</p>

    </div>
    """, unsafe_allow_html=True)

    if st.button("Welcome"):
        # Reset states before restarting
        st.session_state.screen = "welcome"
        st.session_state.index = 0
        st.session_state.score = 0
        st.session_state.start = False  
        st.session_state.last_correct = None
        st.session_state.top = 90
        st.session_state.score_added = False

        st.rerun()



if st.session_state.screen == "leaderboard":
    st.markdown("<h1 style='text-align:center;'>🏆 Leaderboard</h1>", unsafe_allow_html=True)

    grade = st.selectbox("Select Grade", ["All"] + grade_list)
    subject = st.selectbox("Select Subject", ["All"] + subject_list)

    accounts = load_accounts()

    aggregated = {}

    for acc in accounts:
        username = acc["username"]
        history = acc.get("history", [])

        # Compute score based on filters
        if grade == "All" and subject == "All":
            score = sum(h["score"] for h in history)

        elif grade == "All":
            score = sum(h["score"] for h in history if h["subject"] == subject)

        elif subject == "All":
            score = sum(h["score"] for h in history if h["grade"] == grade)

        else:
            score = sum(
                h["score"] for h in history
                if h["grade"] == grade and h["subject"] == subject
            )

        aggregated[username] = {
            "username": username,
            "grade": acc.get("grade", "N/A"),
            "score": score
        }

    # Remove zero-score users
    rows = [v for v in aggregated.values() if v["score"] > 0]

    rows = sorted(rows, key=lambda x: x["score"], reverse=True)

    # Display top 10 only
    top10 = rows[:10]

    medals = {
    1: "🥇",
    2: "🥈",
    3: "🥉"
    }

    if top10:
        for i, entry in enumerate(top10, start=1):
            medal_text = medals.get(i, "")  # Only 1, 2, 3 get medals

            st.markdown(
            f"""
            <div style='padding:12px; margin:8px 0;
                        background:#0055aa; color:white;
                        border-radius:8px; font-size:18px;'>
                <b>Rank {i}</b> : {entry['username']}
                <span style='float:right;'>
                    {entry['score']} pts {medal_text}
                </span>
            </div>
            """,
            unsafe_allow_html=True)
        
    else:
        st.info("No scores yet for this grade/subject.")

    if st.button("⬅ Back"):
        st.session_state.screen = "welcome"
        st.rerun()


     

           

                
