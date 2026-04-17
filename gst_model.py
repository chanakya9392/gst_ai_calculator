import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

MODEL_FILE = "gst_model.pkl"
VECTORIZER_FILE = "vectorizer.pkl"


# -------------------------------
# TRAIN MODEL
# -------------------------------
def train_model():

    data = pd.read_csv("gst_dataset.csv")

    X = data["product"]
    y = data["gst"]

    vectorizer = TfidfVectorizer()
    X_vec = vectorizer.fit_transform(X)

    model = RandomForestClassifier()
    model.fit(X_vec, y)

    # Save model
    pickle.dump(model, open(MODEL_FILE, "wb"))
    pickle.dump(vectorizer, open(VECTORIZER_FILE, "wb"))

    print("✅ Model trained and saved")


# -------------------------------
# LOAD MODEL
# -------------------------------
def load_model():

    if not os.path.exists(MODEL_FILE) or not os.path.exists(VECTORIZER_FILE):
        print("⚠️ Model not found. Training new model...")
        train_model()

    model = pickle.load(open(MODEL_FILE, "rb"))
    vectorizer = pickle.load(open(VECTORIZER_FILE, "rb"))

    return model, vectorizer


# -------------------------------
# PREDICT GST
# -------------------------------
def predict_gst(product_name):

    model, vectorizer = load_model()

    product_vec = vectorizer.transform([product_name])
    gst = model.predict(product_vec)[0]

    return gst