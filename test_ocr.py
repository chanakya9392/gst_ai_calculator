import pytesseract
import cv2
import numpy as np

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_from_image(image_path):

    img = cv2.imread(image_path)

    if img is None:
        return "Error: Image not found"

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    gray = cv2.GaussianBlur(gray, (5,5), 0)

    kernel = np.array([[0,-1,0],[-1,5,-1],[0,-1,0]])
    sharp = cv2.filter2D(gray, -1, kernel)

    _, thresh = cv2.threshold(sharp, 150, 255, cv2.THRESH_BINARY)

    text = pytesseract.image_to_string(thresh, config='--oem 3 --psm 6')

    return text