# 🚨 Triple Riding & Helmet Violation Detection System (YOLOv8 + Streamlit)

An AI-powered **traffic violation detection system** that detects **triple riding** and **helmet violations** from images, videos, or live webcam using **YOLOv8** and **Streamlit**.

---

## 🎯 Project Overview

This system uses **deep learning (YOLOv8)** to automatically detect:

* 🚴‍♂️ Triple Riding (3+ people on a bike)
* 🪖 Helmet Violations (without helmet)
* 🏍️ Motorcycles and riders

All violations are:

* Highlighted visually (bounding boxes)
* Logged into a CSV file with timestamp

---

## 🧠 How It Works

1. Input (Image / Video / Webcam)
2. YOLOv8 Model processes frames
3. Detects objects (triple riding / helmet violation)
4. Displays results in real-time
5. Saves violations into CSV

---

## 🖥️ Features

✅ Real-time detection
✅ Image, video & webcam support
✅ Automatic CSV logging
✅ Simple UI using Streamlit
✅ Lightweight & fast (YOLOv8)

---

## 🧩 Tech Stack

* Python
* YOLOv8 (Ultralytics)
* OpenCV
* Streamlit
* Pandas
* NumPy

---

## 📂 Project Structure

```
triple_helmet_detection/
│
├── app.py
├── models/
│   └── best.pt
├── data/
│   └── violations.csv
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Triple-Riding-Helmet-Violation-Detection-System-YOLOv8-Streamlit-.git
cd triple-riding-detection
```

### 2. Create Virtual Environment (optional)

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Run the Project

```bash
streamlit run app.py
```

Open browser:

```
http://localhost:8501
```

---

## 📊 Output

* Violations displayed on screen
* CSV log stored at:

```
data/violations.csv
```

Example:

| timestamp  | frame_id | violation_type   |
| ---------- | -------- | ---------------- |
| 2026-04-05 | 12       | Triple Riding    |
| 2026-04-05 | 20       | Helmet Violation |

---

## 📸 Detection Colors

* 🔴 Red → Triple Riding
* 🔵 Blue → Helmet Violation
* 🟢 Green → Normal Detection

---

## 💡 Future Improvements

* License Plate Recognition
* SMS / Email Alerts
* Cloud Deployment
* Database Integration

---

## 🙌 Author

**Vighnesh M**

---


