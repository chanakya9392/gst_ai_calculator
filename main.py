import pytesseract
from test_ocr import extract_text_from_image
from text_preprocessing import preprocess_text
from predict_gst import predict_gst
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
import re

# -------------------------------
# STEP 1: OCR
# -------------------------------
text = extract_text_from_image("invoice.png")
print("\nOCR TEXT:\n", text)

# -------------------------------
# STEP 2: CLEAN TEXT
# -------------------------------
clean = preprocess_text(text)
print("\nCLEAN TEXT:\n", clean)

 # -------------------------------
# STEP 3: EXTRACT PRICE (FINAL FIX)
# -------------------------------
import re

price = 0

# Priority 1: number after ₹
match = re.search(r'₹\s*(\d+)', clean)

if match:
    price = float(match.group(1))
else:
    # fallback: number after product
    match = re.search(r'(?:laptop|smartphone|mobile)\s*(\d+)', clean)
    if match:
        price = float(match.group(1))
    else:
        print("❌ Price not found")
        exit()
 
 
# STEP 4: EXTRACT PRODUCT (FINAL FIX)
# -------------------------------
import re

product = "item"

matches = re.findall(r'([a-zA-Z]+)\s*₹?\s*\d+', clean)

# filter unwanted words
ignore_words = ["invoice", "date", "no", "amount", "total", "subtotal"]

for m in matches:
    if m not in ignore_words:
        product = m
        break

print("\nDetected Product:", product)
print("Detected Price:", price)

# -------------------------------
# STEP 5: ML GST PREDICTION
# -------------------------------
gst = predict_gst(product)

cgst = gst / 2
sgst = gst / 2

print("\nML Predicted GST:", gst)

# -------------------------------
# STEP 6: CALCULATION
# -------------------------------
cgst_amt = price * cgst / 100
sgst_amt = price * sgst / 100

total_gst = cgst_amt + sgst_amt
final_amount = price + total_gst

# -------------------------------
# FINAL OUTPUT
# -------------------------------
print("\n====== FINAL RESULT ======")
print("Product:", product)
print("Price:", price)
print("CGST:", cgst_amt)
print("SGST:", sgst_amt)
print("Total GST:", total_gst)
print("Final Amount:", final_amount)