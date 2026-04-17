import pickle

model = pickle.load(open("gst_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

def predict_gst(product):
    vec = vectorizer.transform([product])
    return model.predict(vec)[0]