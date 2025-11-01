# app.py
from flask import Flask, render_template, request
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# INITIAL SETUP
app = Flask(__name__)  # Create Flask app

# Load SMS spam dataset
data = pd.read_csv("SMSSpamCollection", sep="\t", names=["label", "message"])
data['label_num'] = data['label'].map({'ham': 0, 'spam': 1})

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    data['message'], data['label_num'], test_size=0.2, random_state=42
)

# Vectorize text messages (convert text to numbers)
vectorizer = TfidfVectorizer(stop_words='english', lowercase=True)
X_train_tfidf = vectorizer.fit_transform(X_train)

# Train Naive Bayes model
model = MultinomialNB()
model.fit(X_train_tfidf, y_train)

# ROUTES
@app.route("/", methods=["GET", "POST"])
def home():
    prediction = ""  # Default empty
    if request.method == "POST":
        message = request.form["message"]  # Get input from HTML form
        msg_tfidf = vectorizer.transform([message])
        pred = model.predict(msg_tfidf)[0]  # 1 = spam, 0 = safe
        if pred == 1:
            prediction = "🚫 This message is likely SPAM!"
        else:
            prediction = "✅ This message looks safe."
    return render_template("index.html", prediction=prediction)

# RUN SERVER 
if __name__ == "__main__":
    app.run(debug=True)
