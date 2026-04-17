import streamlit as st
import pytesseract
import cv2
import numpy as np
import re
import pandas as pd
from gst_model import predict_gst

# -------------------------------
# LOAD DATASET (FOR PRODUCT LIST)
# -------------------------------
df = pd.read_csv("gst_dataset.csv")
product_list = df["product"].str.lower().tolist()

# -------------------------------
# TESSERACT PATH
# -------------------------------
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="GST Calculator", layout="centered")

# -------------------------------
# UI STYLE
# -------------------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}
.main-card {
    background-color: #2f4f4f;
    padding: 40px;
    border-radius: 20px;
    width: 60%;
    margin: auto;
    margin-top: 50px;
    text-align: center;
}
.badge {
    background-color: #ff7f50;
    color: white;
    padding: 6px 15px;
    border-radius: 20px;
    font-size: 12px;
    display: inline-block;
}
.title {
    font-size: 32px;
    color: white;
    margin-top: 10px;
}
.subtitle {
    color: #dcdcdc;
    margin-bottom: 20px;
}
.upload-box {
    background-color: #3e5c5c;
    padding: 25px;
    border-radius: 15px;
}
.stButton>button {
    background-color: #ff7f50;
    color: white;
    border-radius: 25px;
    padding: 10px 25px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# UI
# -------------------------------
st.markdown('<div class="main-card">', unsafe_allow_html=True)

st.markdown('<div class="badge">WELCOME</div>', unsafe_allow_html=True)
st.markdown('<div class="title">AI Enabled GST Calculator</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Upload invoice and calculate GST using AI</div>', unsafe_allow_html=True)

st.markdown('<div class="upload-box">', unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "Upload Invoice",
    type=["png", "jpg", "jpeg"],
    key="upload1"
)

st.markdown('</div>', unsafe_allow_html=True)

analyze = st.button("Analyze Invoice", key="btn1")

st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# LOGIC
# -------------------------------
if analyze and uploaded_file is not None:

    # Read image
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    img = cv2.imdecode(file_bytes, 1)

    # OCR
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)

    # -------------------------------
    # CLEAN TEXT (IMPORTANT FIRST)
    # -------------------------------
    clean = text.lower().replace(",", "")
    clean = clean.replace("%", "₹")

    # -------------------------------
    # PRICE EXTRACTION
    # -------------------------------
    price = 0
    match = re.search(r'₹\s*(\d+)', clean)
    if match:
        price = float(match.group(1))

    # -------------------------------
    # PRODUCT EXTRACTION (FROM CSV)
    # -------------------------------
    product = "item"

    for p in product_list:
        if p in clean:
            product = p
            break

    # -------------------------------
    # ML PREDICTION
    # -------------------------------
    gst = predict_gst(product)

    cgst = gst / 2
    sgst = gst / 2

    cgst_amt = price * cgst / 100
    sgst_amt = price * sgst / 100
    final = price + cgst_amt + sgst_amt

    # -------------------------------
    # OUTPUT
    # -------------------------------
    st.markdown("## 📊 Result")

    col1, col2 = st.columns(2)

    col1.metric("🛒 Product", product)
    col2.metric("💰 Price", f"₹{price}")

    col1.metric("📈 GST %", gst)
    col2.metric("🧾 Final Amount", f"₹{final}")

    with st.expander("🔍 Details"):
        st.write("CGST:", cgst_amt)
        st.write("SGST:", sgst_amt)
        st.write("OCR TEXT:", text)
        st.write("CLEAN TEXT:", clean)