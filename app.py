import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # Suppresses TensorFlow info/warnings
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0' # Disables oneDNN optimization warnings

import logging
logging.getLogger('absl').setLevel(logging.ERROR)
from flask import Flask, render_template, request, redirect, url_for, session
from datetime import datetime
import sqlite3
import numpy as np
import pickle
from PIL import Image
from tensorflow.keras.models import load_model

app = Flask(__name__)
app.logger.setLevel('DEBUG')
app.secret_key = 'your_secret_key'  # Required for session management


pneumonia_model = load_model('models/pneumonia_model.h5')
pneumonia_model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
with open('models/diabetes_model.pkl', 'rb') as f:
    diabetes_model = pickle.load(f)



@app.route('/')
def home():
    return render_template('home.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            session['user'] = username
            return redirect(url_for('diagnose'))
        else:
            return "Invalid credentials"
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=?", (username,))
        existing_user = cursor.fetchone()

        if existing_user:
            conn.close()
            return "Username already exists. Try another."

        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        conn.close()

        return redirect(url_for('login'))

    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('home'))

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if 'user' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        patient_name = request.form.get('patient_name', 'Anonymous')
        xray_file = request.files.get('xray')

        # Safely get numeric inputs; use None if missing
        def get_float(field):
            value = request.form.get(field)
            return float(value) if value else None

        pregnancies = get_float('Pregnancies')
        glucose = get_float('Glucose')
        fpg = get_float('fpg')
        ogtt = get_float('ogtt')
        blood_pressure = get_float('BloodPressure')
        skin_thickness = get_float('SkinThickness')
        insulin = get_float('Insulin')
        bmi = get_float('BMI')
        dpf = get_float('DiabetesPedigreeFunction')
        age = get_float('Age')

        if xray_file:
            img = Image.open(xray_file).convert('L').resize((224, 224))
            img_array = np.array(img).reshape(1, 224, 224, 1) / 255.0
            pneumo_pred = pneumonia_model.predict(img_array)[0][0]
            pneumonia_result = "Pneumonia Detected" if pneumo_pred > 0.5 else "No Pneumonia"
        else:
            pneumonia_result = "No X-ray uploaded."

        try:
            model_fields = [pregnancies, glucose, blood_pressure, skin_thickness,
                            insulin, bmi, dpf, age]

            if None in model_fields:
                diabetes_result = "Missing input(s) for diabetes prediction"
            else:
                data = [model_fields]  # model expects 2D array
                diabetes_pred = diabetes_model.predict(data)[0]
                diabetes_result = "Diabetic" if diabetes_pred == 1 else "Non-Diabetic"

        except Exception as e:
            diabetes_result = f"Error in diabetes prediction: {e}"

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO predictions (patient_name, date, fpg, ogtt, insulin, age, pneumonia_result, diabetes_result, username)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            patient_name,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            fpg,
            ogtt,
            insulin,
            age,
            pneumonia_result,
            diabetes_result,
            session['user']
        ))
        conn.commit()
        conn.close()

        return render_template('result.html',
                               patient_name=patient_name,
                               pneumonia_result=pneumonia_result,
                               diabetes_result=diabetes_result)

    return render_template('diagnose.html')

@app.route('/diagnose')
def diagnose():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('diagnose.html')
@app.route('/precautions')
def precautions():
    return render_template('precautions.html')

@app.route('/history')
def history():
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    if 'user' not in session:
        return redirect(url_for('login'))
    cursor.execute("SELECT * FROM predictions WHERE username=? ORDER BY id DESC", (session['user'],))

    records = cursor.fetchall()
    conn.close()
    return render_template('history.html', records=records)



if __name__ == '__main__':
    app.run(debug=True)
