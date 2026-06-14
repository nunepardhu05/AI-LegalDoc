# 📄 AI LegalDoc: Multi-Language Legal Document Simplifier & Audio Assistant

## 🌟 Overview

**AI LegalDoc** is an AI-powered web application that simplifies complex legal documents into easy-to-understand language.

The system can:

- Extract text from PDF, DOCX, TXT, and image files.
- Detect scanned documents and perform OCR.
- Generate summaries.
- Identify important clauses.
- Translate content into multiple languages.
- Convert text into speech for accessibility.

This project was developed using **Python**, **Flask**, **NLP**, **OCR**, and **Text-to-Speech technologies**.

---

# 🚀 Features

### 📂 Multi-Format Document Support

Supports:

- PDF (.pdf)
- Word Documents (.docx)
- Text Files (.txt)
- Images (.png, .jpg, .jpeg)

---

### 🔍 OCR for Scanned Documents

If a PDF or image contains no selectable text, the system automatically performs OCR using:

- Tesseract OCR
- OpenCV preprocessing

---

### 📑 Legal Document Detection

Checks whether the uploaded file is a legal document using keyword-based analysis.

Examples:

- Agreement
- Contract
- Liability
- Terms
- Conditions
- Compensation

---

### ✏️ Text Simplification

Complex legal terms are replaced with simpler words.

Example:

| Legal Word | Simplified Word |
|------------|---------------|
| indemnify | compensate |
| terminate | end |
| liable | responsible |
| pursuant | according to |

---

### 📄 Summary Generation

Generates concise summaries from lengthy legal documents.

---

### 📌 Clause Extraction

Identifies important sections such as:

- Payment Clause
- Liability Clause
- Termination Clause
- Obligation Clause

---

### 🌐 Multi-Language Translation

Supports:

- English 🇬🇧
- Hindi 🇮🇳
- Telugu 🇮🇳

---

### 🔊 Text-to-Speech

Converts text into voice using Google Text-to-Speech (gTTS).

Users can listen to the simplified document in:

- English
- Hindi
- Telugu

---

### 🎨 User-Friendly Interface

Built with:

- HTML
- CSS
- JavaScript

Provides a clean and responsive interface.

---

# 🛠 Technologies Used

| Category | Technologies |
|------------|-------------|
| Backend | Python, Flask |
| OCR Engine | Tesseract OCR |
| Computer Vision | OpenCV |
| NLP | spaCy |
| PDF Processing | PyPDF2 |
| Word Document Processing | python-docx |
| Translation | deep-translator |
| Text-to-Speech | gTTS |
| Frontend | HTML, CSS, JavaScript |
| Image Processing | Pillow |
| PDF to Image Conversion | pdf2image |

---

# ⚙ System Workflow

```text
User Uploads Document
            │
            ▼
┌───────────────────────┐
│ File Reader Module    │
└───────────────────────┘
            │
            ▼
┌───────────────────────┐
│ PDF / DOCX / TXT      │
│ Image Processing      │
└───────────────────────┘
            │
            ▼
┌───────────────────────┐
│ OCR Engine            │
│ (Tesseract + OpenCV)  │
└───────────────────────┘
            │
            ▼
┌───────────────────────┐
│ Extracted Text        │
└───────────────────────┘
            │
            ▼
┌───────────────────────┐
│ Legal Document Check  │
└───────────────────────┘
            │
            ▼
┌───────────────────────┐
│ Simplification Module │
└───────────────────────┘
            │
            ▼
┌───────────────────────┐
│ Clause Extraction     │
└───────────────────────┘
            │
            ▼
┌───────────────────────┐
│ Summary Generation    │
└───────────────────────┘
            │
            ▼
┌───────────────────────┐
│ Translation Module    │
└───────────────────────┘
            │
            ▼
┌───────────────────────┐
│ Text-to-Speech Module │
└───────────────────────┘
            │
            ▼
      Final Output
```

---

# 📁 Project Structure

```text
legal-document-simplifier/
│
├── app.py
│
├── templates/
│     ├── index.html
│     └── result.html
│
├── static/
    └── style.css
```

---

# 📦 Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/legal-document-simplifier.git

cd legal-document-simplifier
```

---

## Install Dependencies

```bash
pip install flask
pip install PyPDF2
pip install python-docx
pip install pillow
pip install pytesseract
pip install pdf2image
pip install gtts
pip install deep-translator
pip install opencv-python
pip install numpy
pip install spacy
```

---

## Download spaCy Model

```bash
python -m spacy download en_core_web_sm
```

---

## Install Tesseract OCR

Download and install:

https://github.com/UB-Mannheim/tesseract/wiki

Then update:

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

according to your system path.

---

# ▶ Running the Project

Open VS Code terminal:

```bash
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

---

# 📊 Modules Used

| Module | Purpose |
|---------|---------|
| Flask | Web framework |
| PyPDF2 | PDF text extraction |
| python-docx | DOCX file reading |
| Pillow | Image handling |
| pytesseract | OCR |
| pdf2image | Convert PDF pages into images |
| OpenCV | Image preprocessing |
| spaCy | NLP processing |
| deep-translator | Translation |
| gTTS | Text-to-Speech |

---

# 🎯 Future Improvements

- AI-based legal text simplification using LLMs.
- Named Entity Recognition.
- Clause risk analysis.
- Speech playback controls.
- Support for more Indian languages.
- Document comparison.
- Export summarized files as PDF.
- User authentication system.
- Cloud deployment.

---

# 👨‍💻 Author

## **Parthasaradhi Nune**

**Bachelor of Technology (B.Tech)**

**Computer Science and Engineering (Artificial Intelligence and Machine Learning)**


---

# ⭐ If you found this project useful, consider giving it a star on GitHub!
