import streamlit as st
import pickle
import re

# ---------------- PAGE SETUP ----------------
st.set_page_config(
    page_title="Cricket Sentiment Analyzer",
    page_icon="🏏",
    layout="centered"
)

# ---------------- LOAD MODEL ----------------
model = pickle.load(open("sentiment_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# ---------------- CLEAN TEXT ----------------
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    return text.strip()

# ---------------- STATIC UI STYLE ----------------
st.markdown("""
<style>

.stApp {
    background: radial-gradient(circle at top, #1a001f, #000000);
    color: white;
}

/* Title */
h1 {
    text-align: center;
    color: #d06bff;
    text-shadow: 0px 0px 20px #a855f7;
}

/* Description */
.desc {
    text-align: center;
    color: #d06bff;
    font-size: 18px;
    margin-bottom: 15px;
    text-shadow: 0px 0px 10px #a855f7;
}

/* Input box */
.stTextArea textarea {
    background-color: #111;
    color: white;
    border: 2px solid #a855f7;
    border-radius: 10px;
}

/* Button */
div.stButton > button {
    background: linear-gradient(90deg, #7c3aed, #a855f7);
    color: white;
    border-radius: 10px;
    width: 100%;
    font-size: 18px;
    font-weight: bold;
    box-shadow: 0px 0px 15px #a855f7;
}

/* Result box */
.result {
    padding: 20px;
    text-align: center;
    font-size: 26px;
    font-weight: bold;
    border-radius: 12px;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("Social Media Sentiment Analyzer")

# ---------------- DESCRIPTION ----------------
st.markdown("""
<div class="desc">
Analyze 🏏 cricket tweets & general emotions 
</div>
""", unsafe_allow_html=True)

# ---------------- CRICKET MODE ----------------
cricket_mode = st.toggle("🏏 Enable Cricket Mode")

if cricket_mode:
    st.info("🏏 Cricket Mode Active: analyzing fan reactions & match opinions")

# ---------------- INPUT ----------------
user_input = st.text_area("Enter text here:")

# ---------------- PREDICTION ----------------
if st.button("Predict Sentiment"):

    if user_input.strip() == "":
        st.warning("Please enter some text")

    else:
        cleaned = clean_text(user_input)
        vector = vectorizer.transform([cleaned])
        prediction = model.predict(vector)[0]

        prediction = str(prediction).strip().lower()

        # ---------------- COLOR LOGIC ----------------
        if prediction == "positive":
            glow = "#00ff66"
            emoji = "😊"
            label = "POSITIVE"

        elif prediction == "negative":
            glow = "#ff2d2d"
            emoji = "😢"
            label = "NEGATIVE"

        else:
            glow = "#3b82f6"
            emoji = "😐"
            label = "NEUTRAL"

        # ---------------- SCREEN EDGE GLOW FRAME ----------------
#         st.markdown(f"""
# <style>

# /* keep background */
# .stApp {{
#     background: radial-gradient(circle at top, #1a001f, #000000);
# }}

# /* FULL SCREEN EDGE FRAME (all 4 sides guaranteed) */
# body::before {{
#     content: "";
#     position: fixed;
#     top: 0;
#     left: 0;
#     right: 0;
#     bottom: 0;

#     box-shadow:
#         inset 0 0 0 10px {glow},
#         0 0 30px {glow},
#         0 0 80px {glow};

#     pointer-events: none;
#     z-index: 9999;
# }}

# </style>
# """, unsafe_allow_html=True)
        # ---------------- RESULT ----------------
        st.markdown(
            f"""
            <div class="result" style="background-color:#111; box-shadow:0px 0px 20px {glow};">
                {emoji} {label} SENTIMENT
            </div>
            """,
            unsafe_allow_html=True
        )