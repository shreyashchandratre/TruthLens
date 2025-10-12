# 📰 TruthLens — Fake News Detection Using Machine Learning

TruthLens is an interactive **machine learning-based web application** that detects whether a news article is **Fake** or **Real** using Natural Language Processing (NLP) and classification algorithms.  
The project provides an intuitive **Streamlit** interface with **Light/Dark Mode**, making it both powerful and user-friendly.

---

## 🚀 Features

- 🔍 **Fake vs. Real News Detection** using a trained ML classifier  
- 🧠 **TF-IDF Vectorization** for transforming text into meaningful numerical data  
- 💡 **Interactive Web Interface** built with Streamlit  
- 🎨 **Light & Dark Mode Toggle** for better user experience  
- 📊 **Sidebar Information Panel** describing project details and tech stack  
- ⚡ **Fast & Lightweight** — works instantly with minimal dependencies  

---

## 🧩 Project Overview

Fake news detection is a major challenge in the digital age. TruthLens uses machine learning algorithms to analyze the linguistic and statistical features of text and classify it as **FAKE** or **REAL**.

The app processes the text, cleans it using regex patterns, converts it into vector form using **TF-IDF**, and then feeds it into a **Logistic Regression model** trained on a labeled dataset of news articles.

---

## 🛠️ Technologies Used

| Category | Tools / Libraries |
|-----------|-------------------|
| Programming Language | **Python 3.10+** |
| Web Framework | **Streamlit** |
| Machine Learning | **Scikit-learn** |
| Data Handling | **Pandas**, **NumPy** |
| Model Storage | **Pickle** |
| Text Processing | **Regex**, **String**, **TF-IDF Vectorizer** |
| Styling | **Custom CSS** inside Streamlit |

---

## ⚙️ Machine Learning Workflow

1. **Data Preprocessing**  
   - Removed punctuation, links, numbers, and special characters  
   - Lowercased all text  
   - Cleaned data using regex operations  

2. **Feature Extraction**  
   - Used **TF-IDF Vectorizer** to convert cleaned text into numeric vectors  

3. **Model Training**  
   - Trained a **Logistic Regression classifier** on labeled data (`real` / `fake`)  
   - Evaluated model accuracy, precision, and recall  

4. **Deployment**  
   - Model and vectorizer stored using **pickle**  
   - Integrated with **Streamlit** frontend for instant predictions  

---

## 💻 How to Run the Project

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/truthlens.git
cd truthlens
