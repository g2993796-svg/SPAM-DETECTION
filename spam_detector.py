# 📧 Simple Spam Detector using Machine Learning
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

print("✅ Script started successfully")
print("Loading dataset...")

# LOAD DATA
data = pd.read_csv("SMSSpamCollection", sep="\t", names=["label", "message"])

# PREPROCESS
data['label_num'] = data['label'].map({'ham': 0, 'spam': 1})

# Split
X_train, X_test, y_train, y_test = train_test_split(
    data['message'], data['label_num'], test_size=0.2, random_state=42)

# Convert text → numeric features
vectorizer = TfidfVectorizer(stop_words='english', lowercase=True)
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# TRAIN MODEL
model = MultinomialNB()
model.fit(X_train_tfidf, y_train)

# EVALUATE 
y_pred = model.predict(X_test_tfidf)
print("\n✅ Model accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification report:\n", classification_report(y_test, y_pred))

# USER INPUT TEST
print("\nType a message to test (or 'exit' to quit):")
while True:
    msg = input("You: ")
    if msg.lower() == "exit":
        print("Goodbye!")
        break
    msg_tfidf = vectorizer.transform([msg])
    pred = model.predict(msg_tfidf)[0]
    if pred == 1:
        print("🚫 This message is likely SPAM!\n")
    else:
        print("✅ This message looks safe.\n")
