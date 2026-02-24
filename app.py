import streamlit as st
import joblib
import time

# 1. Page Configuration
st.set_page_config(page_title="AI Phishing Defender", page_icon="🛡️")

# 2. Manual Feature Analysis Logic
def analyze_url_features(url):
    flags = []
    if len(url) > 50:
        flags.append("🚩 URL length is suspicious (too long).")
    if url.count('.') > 3:
        flags.append("🚩 Multiple dots detected (potential sub-domain spoofing).")
    if "@" in url:
        flags.append("🚩 '@' symbol found (often used to mislead users).")
    if "https" not in url.lower():
        flags.append("🚩 Non-secure connection (No HTTPS detected).")
    return flags

# 3. Load ML Models (Original Core)
@st.cache_resource
def load_models():
    model = joblib.load("phishing_model.pkl")
    vectorizer = joblib.load("vectorizer.pkl")
    return model, vectorizer

try:
    model, vectorizer = load_models()
except:
    st.error("Error: Model files not found. Ensure 'phishing_model.pkl' and 'vectorizer.pkl' are in the folder.")

# 4. Sidebar Content
with st.sidebar:
    st.title("🛡️ Control Center")
    st.info("Hybrid AI system for detecting malicious URLs and phishing attempts.")
    st.write("---")
    st.success("AI Model Status: Active")

# 5. Main UI
st.markdown("<h1 style='text-align: center; color: #ff4b4b;'>AI Phishing URL Detector</h1>", unsafe_allow_html=True)
st.write("---")

url = st.text_input("Paste the URL here for deep analysis:", placeholder="https://example.com")

if st.button("Start Analysis"):
    if url:
        with st.spinner('Performing Dual-Scan...'):
            time.sleep(1.5)
            
            # A. AI Prediction
            features = vectorizer.transform([url])
            prediction = model.predict(features)[0]
            
            # B. Manual Characteristics Check
            manual_flags = analyze_url_features(url)
            
            # Display Results
            if prediction == 1 or len(manual_flags) > 0:
                st.error("🚨 Scan Result: Potential Threats Detected!")
                
                # Expandable Technical Details
                with st.expander("🔍 Technical Analysis Details"):
                    if prediction == 1:
                        st.warning("🤖 AI Engine: Identified patterns matching known phishing websites.")
                    for flag in manual_flags:
                        st.write(flag)
                st.snow()
            else:
                st.success("✅ Clean: The URL appears safe based on current analysis.")
                st.balloons()
    else:
        st.warning("Please enter a URL first.")
