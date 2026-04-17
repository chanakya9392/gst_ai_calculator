import re

def preprocess_text(text):

    text = text.lower()

    text = text.replace("inv0ice", "invoice")
    text = text.replace("n0", "no")
    text = text.replace("t0tal", "total")

    # Fix OCR symbol mistakes
    text = text.replace("&", "₹")

    # Fix: 9₹ → 9%
    text = re.sub(r'(\d)₹', r'\1%', text)

    # Fix: %32000 → ₹32000
    text = re.sub(r'%(\d+)', r'₹\1', text)

    text = text.replace(",", "")

    # Keep ₹ and %
    text = re.sub(r'[^\w\s:%./₹-]', '', text)

    text = re.sub(r'\s+', ' ', text)

    return text.strip()