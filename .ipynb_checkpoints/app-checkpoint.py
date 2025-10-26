import streamlit as st
import pickle
import re, string, time
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import tldextract
from PIL import Image
import pytesseract

# Configure Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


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

# ----------------- Credibility Check -----------------
def check_source_credibility(url):
    extracted = tldextract.extract(url)
    domain = f"{extracted.domain}.{extracted.suffix}".lower()

    trusted_sources = ["bbc.com", "reuters.com", "ndtv.com", "thehindu.com", "indiatimes.com"]
    unverified_sources = ["medium.com", "blogspot.com", "substack.com"]
    unreliable_sources = ["fakenews.net", "thefederalist.com", "beforeitsnews.com", "infowars.com"]

    if any(site in domain for site in trusted_sources):
        return "✅ Trusted Source", "green"
    elif any(site in domain for site in unreliable_sources):
        return "🚫 Unreliable Source", "red"
    elif any(site in domain for site in unverified_sources):
        return "⚠️ Unverified Source", "orange"
    else:
        return "ℹ️ Unknown Source", "gray"

# ----------------- Page Config -----------------
st.set_page_config(page_title="TruthLens 📰", page_icon="🧠", layout="centered")

# ----------------- Sidebar -----------------
st.sidebar.title("⚙️ TruthLens Controls")
mode = st.sidebar.radio("🎨 Select Theme Mode:", ["🌞 Light Mode", "🌚 Dark Mode"])
st.sidebar.markdown("---")

# --- About Section (UPDATED) ---
st.sidebar.subheader("🧠 About TruthLens")
st.sidebar.info(
    "TruthLens is an AI-powered application that analyzes text, URLs, or **even news screenshots** to detect whether an article is **Fake** or **Real** using NLP and a trained Logistic Regression model."
)

# --- How It Works Section (UPDATED) ---
with st.sidebar.expander("🛠️ How It Works (ML Workflow)"):
    st.markdown("""
    1.  **Input Processing:** Accepts raw text, a URL, or an **image upload**.
    2.  **OCR (for Images):** Uses **Tesseract OCR** to extract text from uploaded news screenshots.
    3.  **Data Preprocessing:** Removes punctuation, links, special characters, and converts text to lowercase.
    4.  **Feature Extraction:** Uses **TF-IDF Vectorizer** to convert the cleaned text into meaningful numerical vectors.
    5.  **Model Prediction:** The trained **Logistic Regression** classifier predicts the probability of the news being real or fake.
    6.  **Source Check:** For URLs, it also checks the domain against a list of known trusted and unreliable sources.
    """)

# --- Technologies Used Section (UPDATED) ---
with st.sidebar.expander("🚀 Technologies Used"):
    st.markdown("""
    - **Python** (Programming Language)
    - **Streamlit** (Web Framework)
    - **Scikit-learn** (Machine Learning)
    - **Pytesseract (Tesseract OCR)** (Image Text Extraction)
    - **Pillow (PIL)** (Image Processing)
    - **Pickle** (Model Storage)
    - **WordCloud & Matplotlib** (Visualization)
    - **Regex & tldextract** (Text & URL Processing)
    - **Custom CSS** (Styling)
    """)

st.sidebar.markdown("---")
st.sidebar.write("**🧠 TruthLens | © 2025 **")

# ----------------- Theme-based Styling -----------------
if "Light" in mode:
    bg_gradient = "linear-gradient(135deg, #f8f9fa 0%, #e3f2fd 100%)"
    text_color = "#212121"
    accent_color = "#1976d2"
    button_bg = "#1565c0"
    button_hover = "#0d47a1"
    fake_bg = "#ffebee"
    fake_text = "#b71c1c"
    real_bg = "#e8f5e9"
    real_text = "#1b5e20"
else:
    bg_gradient = "linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%)"
    text_color = "#e0e0e0"
    accent_color = "#64b5f6"
    button_bg = "#2196f3"
    button_hover = "#0d47a1"
    fake_bg = "#3b1818"
    fake_text = "#ef9a9a"
    real_bg = "#173a2e"
    real_text = "#a5d6a7"

# ----------------- CSS Styling -----------------
st.markdown(f"""
<style>
    .stApp {{
        background: {bg_gradient};
        font-family: 'Poppins', sans-serif;
        color: {text_color};
    }}
    .main-title {{
        text-align: center;
        color: {accent_color};
        font-size: 3em;
        font-weight: 900;
        margin-top: 10px;
        letter-spacing: 1px;
        text-shadow: 2px 3px 8px rgba(0,0,0,0.25);
    }}
    .sub-title {{
        text-align: center;
        color: {text_color};
        font-size: 1.2em;
        margin-top: -10px;
        margin-bottom: 25px;
        opacity: 0.9;
    }}
    .text-label {{
        color: {accent_color};
        font-weight: 700;
        font-size: 1.1em;
        margin-bottom: 8px;
    }}
    .stTextArea textarea {{
        font-size: 1.05em;
        padding: 16px;
        border-radius: 12px;
        border: 1px solid rgba(150,150,150,0.3);
        box-shadow: 0 4px 15px rgba(0,0,0,0.15);
        background-color: rgba(255,255,255,0.05);
        color: {text_color};
    }}
    .stButton>button {{
        padding: 14px 40px;
        font-size: 1.15em;
        font-weight: 700;
        border-radius: 12px;
        background-color: {button_bg};
        color: white;
        border: none;
        transition: all 0.3s ease-in-out;
        box-shadow: 0 4px 14px rgba(0,0,0,0.25);
    }}
    .stButton>button:hover {{
        background-color: {button_hover};
        transform: scale(1.04);
        cursor: pointer;
    }}
    .result-box {{
        border-radius: 20px;
        padding: 30px;
        font-size: 1.5em;
        text-align: center;
        font-weight: 700;
        margin-top: 35px;
        box-shadow: 0 6px 20px rgba(0,0,0,0.25);
    }}
    hr {{
        margin-top: 25px;
        margin-bottom: 25px;
        border: none;
        height: 1.5px;
        background: linear-gradient(to right, #90caf9, #f48fb1);
        opacity: 0.7;
    }}
</style>
""", unsafe_allow_html=True)

# ----------------- Header -----------------
st.markdown('<p class="main-title">📰 TruthLens</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Unmask Fake News with AI — Fast, Reliable, and Beautiful 🧠</p>', unsafe_allow_html=True)
st.markdown("<hr>", unsafe_allow_html=True)

# ----------------- Input Section -----------------
st.markdown('<p class="text-label">✍️ Paste a news article or URL below:</p>', unsafe_allow_html=True)
news_text = st.text_area("", height=250, placeholder="Paste news content or article link here...")

# ----------------- Image Upload Section -----------------
st.markdown('<p class="text-label">🖼️ Or upload a news image (screenshot or article):</p>', unsafe_allow_html=True)
uploaded_image = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])

# Initialize variable
extracted_text = ""

# ----------------- Prediction -----------------
if st.button("🔍 Analyze News"):
    # --- Case 1: If text is entered ---
    if news_text.strip():
        extracted_text = news_text

    # --- Case 2: If image is uploaded ---
    elif uploaded_image is not None:
        with st.spinner("🧠 Extracting text from image..."):
            img = Image.open(uploaded_image)
            extracted_text = pytesseract.image_to_string(img)
            st.success("✅ Text extracted from image successfully!")
            st.markdown("### 📰 Extracted Text:")
            st.info(extracted_text[:1000] if extracted_text.strip() else "No readable text found in the image.")

    # --- Case 3: No input ---
    else:
        st.warning("⚠️ Please enter some text, URL, or upload an image before analysis.")
        st.stop()

    # --- Continue if text is available ---
    if extracted_text.strip():
        with st.spinner("🧠 Analyzing your input..."):
            time.sleep(1.5)

            # --- Source Credibility Check ---
            if extracted_text.startswith("http"):
                label, color = check_source_credibility(extracted_text)
                st.markdown(f"**🌐 Source Credibility:** <span style='color:{color}; font-weight:700'>{label}</span>", unsafe_allow_html=True)

            # --- Clean and Predict ---
            cleaned_text = clean_text(extracted_text)
            transformed = vectorizer.transform([cleaned_text])
            prediction = model.predict(transformed)[0]
            prob = model.predict_proba(transformed)[0]
            confidence = round(max(prob) * 100, 2)

        # --- Result Display ---
        if prediction == 0:
            st.markdown(f'<div class="result-box" style="background:{fake_bg}; color:{fake_text}">🚨 This news article is <b>FAKE!</b> 🟥</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="result-box" style="background:{real_bg}; color:{real_text}">✅ This news article is <b>REAL!</b> 🟩</div>', unsafe_allow_html=True)

        st.markdown(f"<p style='text-align:center; font-size:1.1em;'>🤖 Model Confidence: <b>{confidence}%</b></p>", unsafe_allow_html=True)

        # --- Keyword Extraction ---
        feature_names = vectorizer.get_feature_names_out()
        sorted_idx = transformed.toarray()[0].argsort()[-10:][::-1]
        keywords = [feature_names[i] for i in sorted_idx]
        st.markdown("<hr>", unsafe_allow_html=True)
        st.markdown("### 🔑 Top 10 Keywords Influencing Prediction")
        st.info(", ".join(keywords))

        # --- Word Cloud Visualization ---
        st.markdown("### ☁️ Word Cloud Visualization")
        wc = WordCloud(width=800, height=400, background_color='white' if "Light" in mode else 'black').generate(cleaned_text)
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.imshow(wc, interpolation='bilinear')
        ax.axis("off")
        st.pyplot(fig)

# ----------------- Footer -----------------
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center; font-size:0.9em; opacity:0.8;'>🧠 TruthLens | © 2025</p>",
    unsafe_allow_html=True
)