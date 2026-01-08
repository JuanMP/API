from sklearn.linear_model import LogisticRegression
import joblib
import os

MODEL_PATH = "model.pkl"

def train_dummy_model():
    X = [[20,1000],[30,2000],[40,3000],[50,4000]]
    y = [0,0,1,1]

    model = LogisticRegression()
    model.fit(X,y)
    joblib.dump(model, MODEL_PATH)

def predict(age, salary):
    if not os.path.exists(MODEL_PATH):
        train_dummy_model()

    model = joblib.load(MODEL_PATH)
    return model.predict([[age, salary]])[0]
