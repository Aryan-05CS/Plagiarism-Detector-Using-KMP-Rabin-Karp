# 📄 Plagiarism Detector Using KMP & Rabin-Karp

A Flask-based plagiarism detection system that analyzes text documents using Data Structures and Algorithms concepts such as KMP String Matching, Rabin-Karp Hashing, N-Gram Phrase Matching, and Similarity Analysis.

---

## 🚀 Project Overview

Plagiarism detection is widely used in universities, publishing platforms, EdTech companies, and content management systems to identify copied or highly similar content.

This project compares two uploaded text documents, detects matching phrases, calculates a similarity score, classifies plagiarism risk, and generates a detailed report through a modern web interface.

---

## 🎯 Features

* Upload Original and Submitted Documents
* Text Preprocessing and Cleaning
* N-Gram Phrase Generation
* KMP String Matching Algorithm
* Rabin-Karp String Matching Algorithm
* Similarity Score Calculation
* Risk Level Classification
* Interactive Web Interface
* Statistics Dashboard
* Matched Phrase Detection
* Flask-Based Backend

---

## 🧠 DSA Concepts Used

### KMP (Knuth-Morris-Pratt)

Efficient pattern matching algorithm that avoids redundant comparisons using the LPS (Longest Prefix Suffix) array.

**Time Complexity:**

O(N + M)

---

### Rabin-Karp

Hash-based string matching algorithm using rolling hashes for efficient pattern detection.

**Average Time Complexity:**

O(N + M)

---

### N-Gram Matching

Uses a sliding window approach to generate phrases of multiple words for more accurate plagiarism detection.

Example:

Data Structures and Algorithms are

Structures and Algorithms are Fundamental

Algorithms are Fundamental Concepts

---

### Additional Concepts

* Hashing
* Sliding Window
* Sets
* Arrays
* String Processing
* File Handling

---

## 🏗️ Project Architecture

Input Documents

↓

Text Preprocessing

↓

Tokenization

↓

N-Gram Generation

↓

KMP Matching

*

Rabin-Karp Matching

↓

Similarity Calculation

↓

Risk Analysis

↓

Result Dashboard

---

## 📁 Folder Structure

Plagiarism-Detector-Using-KMP-Rabin-Karp/

├── app.py

├── main.py

├── documents/

│ ├── original.txt

│ └── submitted.txt

├── src/

│ ├── file_reader.py

│ ├── preprocess.py

│ ├── kmp.py

│ ├── rabin_karp.py

│ ├── ngram.py

│ ├── similarity.py

│ └── report.py

├── templates/

│ ├── index.html

│ └── result.html

├── static/

│ └── style.css

├── outputs/

├── requirements.txt

└── README.md

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/Aryan-05CS/Plagiarism-Detector-Using-KMP-Rabin-Karp

cd Plagiarism-Detector-Using-KMP-Rabin-Karp
```

### Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## 📊 Sample Output

Similarity Score: 74.53%

Risk Level: HIGH

Original Words: 107

Submitted Words: 110

Matched Phrases: 79

---

## 📸 Screenshots

### Home Page

Add image:

images/home-page.png

### Files Uploaded

Add image:

images/files-uploaded.png

### Result Dashboard

Add image:

images/result-dashboard.png

### Matched Phrases

Add image:

images/matched-phrases.png

---

## 💼 Resume Description

Developed a plagiarism detection system using KMP and Rabin-Karp string matching algorithms. Implemented N-Gram phrase matching, hashing, sliding window techniques, and similarity analysis to identify copied content and generate plagiarism reports through a Flask-based web interface.

---

## 🎓 Learning Outcomes

* String Matching Algorithms
* KMP Algorithm Implementation
* Rabin-Karp Hashing Technique
* Flask Web Development
* Text Processing
* Similarity Analysis
* File Upload Handling
* Software Project Architecture
* Git and GitHub Workflow

---

## 🔮 Future Improvements

* PDF File Support
* DOCX File Support
* Downloadable PDF Reports
* Multi-Document Comparison
* Highlight Copied Sentences
* Database Integration
* User Authentication
* Cloud Deployment

---

## 👨‍💻 Author

Aryan Choughule

Data Structures & Algorithms Project

Cybersecurity & Software Development Enthusiast
