Spam Detection Web App (Flask + ML)

This project is a Machine Learning–powered Spam Detection Web Application built using Flask, Scikit-learn, and Python.
It classifies user-entered text as Spam or Not Spam in real-time.

🛠 1. How to Download the Project
Option A: Clone using Git
git clone https://github.com/g2993796-svg/spam-detection.git

Option B: Download ZIP

Go to the repository

Click Code → Download ZIP

Extract the folder

Open it in VS Code

🧩 2. Install Requirements (Only Once)

Before running anything, open VS Code Terminal and install the required Python packages:

pip install flask scikit-learn pandas numpy

🟦 3. Create & Activate Virtual Environment (Recommended)
Windows
python -m venv venv


Activate:

venv\Scripts\activate


Deactivate:

deactivate

📦 4. Required Files Inside the Project

Make sure the following files exist in your folder:

app.py
train_model.py
model.pkl
vectorizer.pkl
templates/index.html


If any file is missing, the app will NOT work.

🚀 5. How to Run the Flask App

After activating virtual environment, run:

python app.py


You will see:

Running on http://127.0.0.1:5000


Open this link in your browser manually.

🛑 6. How to Stop the Flask Server

In the terminal:

CTRL + C


This cleanly stops the server.

⚠️ 7. If Spam Messages Show as “Safe” — FIX THIS

If someone enters a spam message like "You have won ₹10,000!!!"
but the app says “This message looks safe”, they must:

Step 1 — Retrain the model

Run:

python train_model.py


This will regenerate:

model.pkl
vectorizer.pkl

Step 2 — Restart the Flask App
python app.py


Now it will classify correctly.

🧪 8. Optional: Test the Model from Terminal
python train_model.py


This will show training accuracy and update the model.

🩹 9. Troubleshooting
❌ Error: model.pkl not found

Run:

python train_model.py

❌ App not opening

Make sure Flask is installed:

pip install flask

❌ "Command not recognized"

Activate venv:

venv\Scripts\activate

❌ HTML not loading

Ensure the folder structure:

templates/
    index.html
app.py

🎉 10. Project Successfully Runs When You See:

✔ Text box loads
✔ Button works
✔ Spam / Safe message appears
✔ Animations for spam message work correctly
