# 🏥 Clinical Diagnostic Network (CDN)
### AI-Driven Clinical Diagnostic System for Diabetes and Pneumonia Detection

## 📌 Project Overview

Clinical Diagnostic Network (CDN) is an AI-powered healthcare application designed to assist in the early screening of diabetes and pneumonia using Machine Learning and Deep Learning techniques.

The system integrates clinical data analysis and medical image processing to provide two diagnostic predictions through a single platform.

- **Diabetes Prediction:** Uses patient clinical parameters and a Machine Learning model to predict the possibility of diabetes.
- **Pneumonia Detection:** Uses chest X-ray images and a Convolutional Neural Network (CNN) to identify possible signs of pneumonia.

The application provides a user-friendly interface where patients can enter clinical information, upload chest X-ray images, view prediction results, and access previous diagnostic history.

**Note:** This application is intended for preliminary screening and educational purposes. It does not replace professional medical diagnosis.

---

## ✨ Key Features

- **Dual Disease Prediction:** Supports diabetes and pneumonia screening within one application.
- **Machine Learning Integration:** Uses Logistic Regression for diabetes prediction.
- **Deep Learning Integration:** Uses a CNN model for pneumonia detection.
- **Chest X-ray Analysis:** Processes uploaded medical images for pneumonia screening.
- **Clinical Data Analysis:** Evaluates patient parameters for diabetes prediction.
- **User Authentication:** Provides login and registration functionality.
- **Diagnostic History:** Allows users to review previous prediction records.
- **Precautions:** Displays general health precautions and awareness information.
- **User-Friendly Interface:** Designed with accessibility and simplicity in mind.

---

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Deep Learning | TensorFlow, Keras |
| Data Processing | NumPy, Pandas |
| Image Processing | Pillow, OpenCV (if integrated) |
| Frontend | Web-based user interface |
| Backend | Python |
| Model Storage | Pickle, HDF5 |
| Development Tools | VS Code, Jupyter Notebook |

---

## 🧠 AI/ML Models

### 1. Diabetes Prediction
- Algorithm: Logistic Regression
- Library: Scikit-learn
- Model file: `diabetes_model.pkl`
- Input parameters:
  - Pregnancies
  - Blood Pressure
  - Skin Thickness
  - Insulin
  - BMI
  - Diabetes Pedigree Function
  - Age

### 2. Pneumonia Detection
- Algorithm: Convolutional Neural Network (CNN)
- Framework: TensorFlow / Keras
- Model file: `pneumonia_model.h5`
- Input: Chest X-ray images
- Image preprocessing: Grayscale conversion and resizing to 224 × 224 pixels.
- Output: Pneumonia prediction result.

---

## 📂 Project Structure

```text
Clinical_Diagnostic_Network/
│
├── models/
│   ├── diabetes_model.pkl
│   └── pneumonia_model.h5
│
├── datasets/
│   └── chest_xray/
│       ├── train/
│       └── val/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

*The structure above is a suggested organization. Adapt it to match your actual project files.*

---

## ⚙️ Installation and Setup

### Prerequisites

Make sure the following are installed:

- Python 3.10 or compatible version
- pip package manager
- Visual Studio Code (recommended)
- Git

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
```

### Step 2: Navigate to the Project Directory

```bash
cd Clinical_Diagnostic_Network
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

Run the application using the entry point configured in your project.

For example, if your main file is `app.py`:

```bash
python app.py
```

---

## 🔄 Application Workflow

1. Open the Clinical Diagnostic Network application.
2. Register or log in to the system.
3. Navigate to the diagnosis page.
4. Enter the required clinical information for diabetes prediction.
5. Upload a chest X-ray image for pneumonia detection.
6. Submit the information for analysis.
7. View both prediction results on the diagnosis page.
8. Access previous records through the History section.
9. View general health precautions when required.

---

## 🚀 Future Enhancements

- Integration of additional disease prediction models.
- Improved model accuracy through larger and more diverse datasets.
- Integration with electronic health records.
- Cloud-based deployment.
- Enhanced patient data security.
- Doctor consultation and appointment integration.
- Improved explainability of AI predictions.

---

## 🎯 Project Objective

The primary objective of Clinical Diagnostic Network is to demonstrate how Artificial Intelligence, Machine Learning, and Deep Learning can be integrated into a unified healthcare screening platform.

By combining clinical parameter analysis with medical image processing, CDN aims to make preliminary disease screening more accessible, efficient, and convenient.

---

## ⚠️ Disclaimer

Clinical Diagnostic Network is an academic project developed for educational and research purposes. Its predictions are not a substitute for professional medical advice, diagnosis, or treatment. Always consult qualified healthcare professionals for medical decisions.

---

## 👩‍💻 Contributors

Developed as an academic project.

**Project Name:** Clinical Diagnostic Network (CDN)

**Domain:** Artificial Intelligence | Machine Learning | Healthcare Technology

---

⭐ If you find this project interesting, consider giving the repository a star!
