# 🌱 Smart Crop Recommendation System

A Machine Learning-powered web application that recommends the most suitable crop based on soil nutrients and environmental conditions. The application is built using **Python**, **Flask**, providing farmers and agriculture enthusiasts with quick and accurate crop recommendations.

---

## 📌 Project Overview

The Smart Crop Recommendation System predicts the best crop to cultivate using important agricultural parameters such as:

- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- Soil pH
- Rainfall

The application loads a trained Machine Learning model and displays the predicted crop along with additional information about it.

---

## ✨ Features

- 🌾 Predicts the most suitable crop
- 🤖 Machine Learning-based prediction
- 📊 Uses trained Scikit-learn model
- 🌡️ Accepts soil and weather parameters
- 📄 Displays detailed crop information
- 📈 Shows prediction confidence score (if supported by the model)
- 💻 Simple and responsive Flask web interface

---

## 🛠️ Technologies Used

- Python
- Flask
- NumPy
- Scikit-learn
- Joblib
- HTML5
- CSS3

---

## 📂 Project Structure

```
Crop_recommendation/
│
├── app.py
├── crop_info.py
├── crop_recommendation_model.pkl
├── label_encoder.pkl
├── requirements.txt
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│
└── model/
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
 git clone https://github.com/jaspreetkaur076/Crop_Recommendation_model.git
```

### 2. Navigate to the project

```bash
cd Crop_recommendation
```

### 3. Create Virtual Environment (Optional)

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000/
```

---

## 📝 Input Parameters

Enter the following values:

- Nitrogen
- Phosphorus
- Potassium
- Temperature
- Humidity
- Soil pH
- Rainfall

---

## 📊 Output

The application predicts:

- Recommended Crop
- Crop Details
- Prediction Confidence (if available)

---

## 🧠 Machine Learning Workflow

1. Collect agricultural dataset
2. Preprocess the data
3. Train the Machine Learning model
4. Save the trained model
5. Load the model using Joblib
6. Accept user input through Flask
7. Predict the suitable crop
8. Display crop information and confidence score

---

## 🚀 Future Improvements

- Support multiple Machine Learning algorithms
- Weather API integration
- Fertilizer recommendation
- Soil health analysis
- Disease detection
- Multi-language support
- Mobile-friendly interface
- Database integration
- User authentication

---

## 📸 Screenshots

Add screenshots here.

Example:

```
screenshots/
│
├── home.png
├── prediction.png
└── result.png
```

---

## 📦 Requirements

Install all required libraries using:

```bash
pip install -r requirements.txt
```

---

## 👨‍💻 Author

**Harman Kaur**

GitHub:
https://github.com/Harmankaur07

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

---

## 📄 License

This project is intended for educational and learning purposes.