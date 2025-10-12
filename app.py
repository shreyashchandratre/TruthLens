# app.py
import streamlit as st
import pickle
import re, string

# ----------------- Load Model and Vectorizer -----------------
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# ----------------- Helper Function -----------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'\[.*?\]', '', text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub(r'[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub(r'\n', ' ', text)
    text = re.sub(r'\w*\d\w*', '', text)
    return text.strip()

# ----------------- Page Config -----------------
st.set_page_config(
    page_title="TruthLens 📰",
    page_icon="🧠",
    layout="centered"
)

# ----------------- Sidebar -----------------
st.sidebar.title("🧠 TruthLens Settings")

# Mode Toggle
mode = st.sidebar.radio("🎨 Select Theme Mode:", ["🌞 Light Mode", "🌚 Dark Mode"])

st.sidebar.markdown("---")
st.sidebar.subheader("📘 Project Details")
st.sidebar.write(
    "TruthLens is a **Machine Learning-powered Fake News Detection Tool** that predicts whether a given news article is *Real* or *Fake* based on its text content."
)

st.sidebar.subheader("⚙️ Technologies Used")
st.sidebar.markdown("""
- **Python** 🐍  
- **Streamlit** — Web Interface  
- **Scikit-learn** — ML Algorithm  
- **Pandas** — Data Handling  
- **Pickle** — Model Storage  
- **Regex / String** — Text Cleaning
""")

st.sidebar.subheader("📊 Model Info")
st.sidebar.write(
    "Built using a **TF-IDF Vectorizer** + **Logistic Regression Classifier**, trained on a labeled dataset of Fake and Real news."
)

# ----------------- Theme-based Styling -----------------
if "Light" in mode:
    bg_gradient = "linear-gradient(135deg, #E3F2FD 0%, #FCE4EC 100%)"
    text_color = "#212121"
    accent_color = "#1565c0"
    button_bg = "#1565c0"
    button_hover = "#0d47a1"
    fake_bg = "#ffebee"
    fake_border = "#ef9a9a"
    fake_text = "#c62828"
    real_bg = "#e8f5e9"
    real_border = "#a5d6a7"
    real_text = "#2e7d32"
else:
    bg_gradient = "linear-gradient(135deg, #1a1a1a 0%, #2a2a2a 100%)"
    text_color = "#e0e0e0"
    accent_color = "#64b5f6"
    button_bg = "#1976d2"
    button_hover = "#0d47a1"
    fake_bg = "#3c1f1f"
    fake_border = "#ef5350"
    fake_text = "#ef9a9a"
    real_bg = "#1f3c2f"
    real_border = "#81c784"
    real_text = "#a5d6a7"

# ----------------- CSS Styling -----------------
st.markdown(f"""
<style>
    .stApp {{
        background: {bg_gradient};
        font-family: 'Poppins', sans-serif;
        color: {text_color};
    }}

    /* Header */
    .main-title {{
        text-align: center;
        color: {accent_color};
        font-size: 3em;
        font-weight: 900;
        margin-top: 10px;
        text-shadow: 2px 2px 5px rgba(0,0,0,0.2);
    }}
    .sub-title {{
        text-align: center;
        color: {text_color};
        font-size: 1.3em;
        margin-top: -10px;
        margin-bottom: 25px;
        opacity: 0.9;
    }}

    /* Label */
    .text-label {{
        color: {accent_color};
        font-weight: 700;
        font-size: 1.2em;
        margin-bottom: 8px;
    }}

    /* Text Area */
    .stTextArea textarea {{
        font-size: 1.1em;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid rgba(150,150,150,0.2);
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
        background-color: rgba(255,255,255,0.05);
        color: {text_color};
    }}

    /* Button */
    .stButton>button {{
        padding: 14px 40px;
        font-size: 1.2em;
        font-weight: 700;
        border-radius: 12px;
        background-color: {button_bg};
        color: white;
        border: none;
        transition: all 0.3s ease-in-out;
        box-shadow: 0 3px 10px rgba(0,0,0,0.3);
    }}
    .stButton>button:hover {{
        background-color: {button_hover};
        transform: scale(1.05);
        cursor: pointer;
    }}

    /* Result Box */
    .result-box {{
        border-radius: 20px;
        padding: 35px;
        font-size: 1.6em;
        text-align: center;
        font-weight: 700;
        margin-top: 40px;
        margin-bottom: 25px;
        box-shadow: 0 6px 20px rgba(0,0,0,0.2);
    }}
    .fake {{
        background-color: {fake_bg};
        color: {fake_text};
        border: 2px solid {fake_border};
    }}
    .real {{
        background-color: {real_bg};
        color: {real_text};
        border: 2px solid {real_border};
    }}

    /* Divider */
    hr {{
        margin-top: 30px;
        margin-bottom: 30px;
        border: none;
        height: 1.5px;
        background: linear-gradient(to right, #90caf9, #f48fb1);
        opacity: 0.6;
    }}
</style>
""", unsafe_allow_html=True)

# ----------------- Header -----------------
st.markdown('<p class="main-title">📰 TruthLens</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Verify whether a news article is <b>Fake</b> or <b>Real</b> — powered by Machine Learning 🧠</p>', unsafe_allow_html=True)
st.markdown("<hr>", unsafe_allow_html=True)

# ----------------- Input Section -----------------
st.markdown('<p class="text-label">✍️ Enter or paste your news article below:</p>', unsafe_allow_html=True)
news_text = st.text_area("", height=250, placeholder="Paste news content here...")

# ----------------- Prediction -----------------
if st.button("🔍 Analyze News"):
    if news_text.strip() == "":
        st.warning("⚠️ Please enter some text before analysis.")
    else:
        cleaned_text = clean_text(news_text)
        transformed = vectorizer.transform([cleaned_text])
        prediction = model.predict(transformed)[0]

        if prediction == 0:
            st.markdown(f'<div class="result-box fake">🚨 This news article is <b>FAKE!</b> 🟥</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="result-box real">✅ This news article is <b>REAL!</b> 🟩</div>', unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

