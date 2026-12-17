Python

import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

app = FastAPI(title="Email Spam Detection API")

# Sample training data
messages = [
    "Win a free prize now",
    "Claim your cash reward",
    "Congratulations you won",
    "Click here to get free money",
    "Meeting is scheduled for tomorrow",
    "Please send the project report",
    "Are you coming to class",
    "Let's discuss the assignment"
]

labels = [
    "spam", "spam", "spam", "spam",
    "not spam", "not spam", "not spam", "not spam"
]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)

model = MultinomialNB()
model.fit(X, labels)

# Database
conn = sqlite3.connect("spam_history.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    message TEXT,
    prediction TEXT
)
""")
conn.commit()

class EmailRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "Email Spam Detection API is running"}

@app.post("/predict")
def predict_email(request: EmailRequest):
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message is empty")

    vector = vectorizer.transform([request.message])
    prediction = model.predict(vector)[0]

    cursor.execute(
        "INSERT INTO predictions (message, prediction) VALUES (?, ?)",
        (request.message, prediction)
    )
    conn.commit()

    return {"message": request.message, "prediction": prediction}

@app.get("/history")
def get_history():
    cursor.execute("SELECT * FROM predictions")
    rows = cursor.fetchall()

    return [
        {"id": row[0], "message": row[1], "prediction": row[2]}
        for row in rows
    ]

