# Visitor System 👤

> An AI-powered Visitor Management System built using Python, OpenCV, Face Recognition, and SQLite to automatically identify visitors, maintain visit history, and generate visitor analytics.

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green?logo=opencv)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue?logo=sqlite)
![Face Recognition](https://img.shields.io/badge/AI-Face%20Recognition-red)
![Status](https://img.shields.io/badge/Status-Completed-success)

---

# 📖 Overview

Visitor System is a desktop-based facial recognition application designed to automate visitor registration and attendance.

Instead of manually recording visitors, the system captures faces through a webcam, recognizes known visitors using facial encodings, stores every visit in an SQLite database, and generates visitor statistics.

The project demonstrates the integration of Computer Vision, Face Recognition, Database Management, and Real-Time Image Processing.

---

# ✨ Features

## 🎥 Real-Time Face Recognition

- Live webcam detection
- Automatic face recognition
- Unknown visitor detection
- Real-time face tracking

---

## 📸 Face Dataset Creation

- Capture multiple face images
- Automatic image saving
- Face cropping
- Duplicate prevention using timed capture

---

## 🧠 Face Encoding

- Generate facial embeddings
- Store encodings in Pickle format
- Incrementally update encoding database
- Limit maximum encodings per user

---

## 🗄 Visitor Database

Stores

- Visitor Name
- First Visit
- Last Visit
- Visit Count
- Individual Visit Logs

SQLite is used for local persistent storage.

---

## 📊 Visitor Analytics

Generate reports for

- Total Visits
- Unique Visitors
- Repeat Visitors
- New Visitors

---

## 🔍 Face Detection

- Haar Cascade Detection
- HOG Face Recognition
- CNN Encoding Support

---

# 🛠 Tech Stack

## Programming Language

- Python

## Computer Vision

- OpenCV

## Face Recognition

- face_recognition
- dlib

## Database

- SQLite3

## Data Storage

- Pickle (.pkl)

## Machine Learning

- Face Embeddings
- LBPH Face Recognizer
- Haar Cascade

---

# 🏗 System Architecture

```text
                Webcam
                   │
                   ▼
        Face Detection (OpenCV)
                   │
                   ▼
      Face Recognition (dlib)
                   │
                   ▼
     Compare with Encodings.pkl
                   │
        ┌──────────┴───────────┐
        │                      │
   Known Visitor          Unknown Visitor
        │
        ▼
 Update SQLite Database
        │
        ▼
  Visitor Analytics Report
```

---

# 📂 Project Structure

```text
Visitor-System
│
├── dataset/
│
├── capture_faces.py
├── encode_faces.py
├── recognize.py
├── train_model.py
├── analytics.py
├── database.py
├── face_detect.py
├── checking_image.py
├── Cameratest.py
│
├── visitors.db
├── encodings.pkl
├── face_model.xml
│
└── README.md
```

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/Priyanshu20511/Visitor-System.git

cd Visitor-System
```

---

## Install Dependencies

```bash
pip install opencv-python

pip install face-recognition

pip install numpy
```

---

## Initialize Database

```bash
python database.py
```

---

## Capture Visitor Images

```bash
python capture_faces.py
```

---

## Generate Face Encodings

```bash
python encode_faces.py
```

---

## Run Visitor Recognition

```bash
python recognize.py
```

---

## Generate Analytics

```bash
python analytics.py
```

---

# 🗄 Database Schema

## visitors

| Column | Description |
|---------|-------------|
| id | Primary Key |
| name | Visitor Name |
| first_visit | First Visit Time |
| last_visit | Last Visit Time |
| visit_count | Number of Visits |

---

## visits

| Column | Description |
|---------|-------------|
| visit_id | Primary Key |
| name | Visitor Name |
| timestamp | Visit Timestamp |

---

# ⚡ Workflow

1. Capture visitor images
2. Store images inside dataset
3. Generate facial encodings
4. Start live recognition
5. Recognize visitor
6. Update database
7. Display visitor information
8. Generate analytics report

---

# 📊 Analytics

The system provides

- Total Visitors
- Unique Visitors
- Repeat Visitors
- New Visitors

---

# 🚀 Future Improvements

- GUI Dashboard using PyQt
- Admin Login
- Unknown Visitor Alerts
- Email Notifications
- Visitor Photo History
- CSV & PDF Report Export
- Cloud Database Support
- Multi-Camera Support
- Attendance Dashboard
- Visitor Search Interface

---

# 📚 Learning Outcomes

- Computer Vision using OpenCV
- Face Recognition using dlib
- SQLite Database Integration
- Real-Time Image Processing
- Python Automation
- Image Dataset Creation
- Machine Learning Pipelines

---

# 📄 License

This project is licensed under the MIT License.

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
