
import streamlit as st
import random
import time

st.set_page_config(
    page_title="KeyRush",
    page_icon="⚡",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #10111b;
    color: white;
}
h1 {
    color: #a78bfa;
    font-size: 55px;
    text-align: center;
}
.subtitle {
    text-align: center;
    color: #888;
}
.stButton button {
    background: #8b5cf6;
    color: white;
    border: none;
    border-radius: 10px;
    width: 100%;
    font-weight: bold;
}
.stTextArea textarea {
    background: #202033;
    color: white;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# Languages
texts = {
    "English": [
        "Dream big work hard and make your goals happen.",
        "Technology creates new opportunities for everyone.",
        "Practice every day and become better than yesterday.",
        "Great things take time patience and dedication."
    ],
    "Монгол": [
        "Мөрөөдлөө биелүүлэхийн тулд өдөр бүр хичээ.",
        "Технологи хүн бүрт шинэ боломжийг бий болгодог.",
        "Өнөөдрөөс илүү сайн болохын тулд дасгал хий.",
        "Амжилтад хүрэхэд тэвчээр болон хөдөлмөр хэрэгтэй."
    ]
}

# Session
defaults = {
    "started": False,
    "finished": False,
    "best": 0,
    "start_time": None,
    "sentence": random.choice(texts["English"]),
    "duration": 30,
    "result": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# Header
st.markdown("<h1>⚡ KEYRUSH</h1>", unsafe_allow_html=True)
st.markdown(
    "<p class='subtitle'>TYPE FAST. THINK FASTER.</p>",
    unsafe_allow_html=True
)

st.divider()

# Settings
left, right = st.columns(2)

with left:
    language = st.selectbox(
        "Language / Хэл",
        ["English", "Монгол"]
    )

with right:
    duration = st.selectbox(
        "Test duration / Хугацаа",
        [15, 30, 60]
    )

# New sentence when settings change
settings = (language, duration)

if "previous_settings" not in st.session_state:
    st.session_state.previous_settings = settings

if settings != st.session_state.previous_settings:
    st.session_state.sentence = random.choice(texts[language])
    st.session_state.started = False
    st.session_state.finished = False
    st.session_state.previous_settings = settings
    st.rerun()

st.session_state.duration = duration

st.divider()

st.subheader("YOUR CHALLENGE / ТАНЫ ДАСГАЛ")
st.info(st.session_state.sentence)

# Start
if not st.session_state.started and not st.session_state.finished:
    if st.button("START RUSH ⚡"):
        st.session_state.started = True
        st.session_state.start_time = time.time()
        st.rerun()

# Typing
if st.session_state.started:

    typed = st.text_area(
        "Start typing / Бичиж эхлээрэй",
        height=140,
        key="typing"
    )

    elapsed = time.time() - st.session_state.start_time
    remaining = max(0, duration - int(elapsed))

    st.metric("TIME LEFT / ҮЛДСЭН ХУГАЦАА", f"{remaining}s")

    if remaining == 0 or st.button("FINISH / ДУУСГАХ"):

        elapsed = min(time.time() - st.session_state.start_time, duration)
        elapsed = max(elapsed, 0.01)

        target = st.session_state.sentence

        correct = sum(
            1 for a, b in zip(typed, target) if a == b
        )

        accuracy = correct / max(len(typed), 1) * 100

        words = sum(
            1 for a, b in zip(typed.split(), target.split())
            if a == b
        )

        wpm = words / (elapsed / 60)

        st.session_state.result = {
            "wpm": round(wpm),
            "accuracy": round(accuracy, 1)
        }

        st.session_state.best = max(
            st.session_state.best,
            round(wpm)
        )

        st.session_state.started = False
        st.session_state.finished = True
        st.rerun()

# Results
if st.session_state.finished:

    st.subheader("YOUR RESULTS / ТАНЫ ҮР ДҮН")

    a, b, c = st.columns(3)

    a.metric("WPM", st.session_state.result["wpm"])
    b.metric("ACCURACY", f'{st.session_state.result["accuracy"]}%')
    c.metric("PERSONAL BEST", st.session_state.best)

    st.success("RUSH COMPLETED! ⚡")

    if st.button("PLAY AGAIN ↻"):
        st.session_state.finished = False
        st.session_state.sentence = random.choice(texts[language])
        st.rerun()

st.divider()

st.markdown(
    "<p style='text-align:center;color:#777;'>"
    "KEYRUSH © 2026 | SPEED IS YOUR POWER"
    "</p>",
    unsafe_allow_html=True
)
