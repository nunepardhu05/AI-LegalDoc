# 📄 AI Legal Document Simplifier

## Overview

AI Legal Document Simplifier is a Flask-based NLP application designed to help ordinary people understand complex legal documents. The system accepts documents or images as input, determines whether they are legal documents, extracts text, simplifies legal language, generates summaries, identifies important clauses, and provides text-to-speech output in multiple languages.

---

# Features

✅ Upload PDF documents

✅ Upload DOCX documents

✅ Upload TXT files

✅ Upload scanned images (JPG, PNG)

✅ OCR support for scanned documents

✅ Detect whether a document is legal or not

✅ Simplify legal terminology into plain English

✅ Extract important clauses

✅ Generate document summaries

✅ Convert text into speech

✅ English, Hindi, and Telugu voice support

---

# Technologies Used

| Component | Technology |
|------------|------------|
| Programming Language | Python |
| Backend Framework | Flask |
| OCR Engine | Tesseract OCR |
| PDF Processing | PyPDF2 |
| DOCX Processing | python-docx |
| Image Processing | Pillow |
| OCR Library | pytesseract |
| PDF-to-Image Conversion | pdf2image |
| Text-to-Speech | gTTS |
| Frontend | HTML, CSS |
| Template Engine | Jinja2 |

---

# System Architecture

```
User
  ↓
Upload Document
  ↓
File Reader
  ↓
OCR (For Images and Scanned PDFs)
  ↓
Text Extraction
  ↓
Legal Document Detection
  ↓
Text Simplification
  ↓
Clause Extraction
  ↓
Summary Generation
  ↓
Text-to-Speech Conversion
  ↓
Display Results
```

---

# How the System Works

## Step 1: Input

The user can upload:

- PDF files
- DOCX files
- TXT files
- JPG images
- PNG images

or manually paste text.

---

## Step 2: Text Extraction

### TXT Files

```python
file.read().decode("utf-8")
```

### DOCX Files

```python
doc = docx.Document(file)
```

### PDF Files

```python
reader = PyPDF2.PdfReader(file)
```

### Images

```python
img = Image.open(file)
text = pytesseract.image_to_string(img)
```

### Scanned PDFs

```python
images = convert_from_bytes(file.read())
```

---

## Step 3: Legal Document Detection

The system searches for legal keywords.

Example:

```python
legal_terms = [
    "agreement",
    "contract",
    "liability",
    "obligation",
    "termination",
    "damages"
]
```

The legal score increases whenever a legal keyword is found.

```python
score += 1
```

If at least three legal terms are detected:

```python
return score >= 3
```

the document is classified as a legal document.

---

## Step 4: Text Simplification

A dictionary is used to replace difficult legal words with simpler alternatives.

Example:

```python
legal_dictionary = {
    "indemnify": "compensate",
    "liable": "responsible",
    "terminate": "end"
}
```

### Original

```
The party shall indemnify the other party.
```

### Simplified

```
The party shall compensate the other party.
```

---

## Step 5: Clause Extraction

The system identifies important clauses such as:

- Payment Clause
- Liability Clause
- Termination Clause

Example:

```python
if "payment" in text:
```

---

## Step 6: Summary Generation

Currently, the application generates a simple summary using the first few sentences.

```python
sentences = text.split(".")
```

Summary generation:

```python
summary = ". ".join(sentences[:2])
```

---

## Step 7: Text-to-Speech

Google Text-to-Speech (gTTS) is used to convert text into speech.

```python
tts = gTTS(text=text, lang=lang)
```

Supported languages:

### English

```python
lang = "en"
```

### Hindi

```python
lang = "hi"
```

### Telugu

```python
lang = "te"
```

---

# Project Structure

```
legal-document-simplifier
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates
│   ├── index.html
│   └── result.html
│
├── static
│   └── style.css
│
└── uploads
```

---

# Installation

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/legal-document-simplifier.git
```

Move into the project directory:

```bash
cd legal-document-simplifier
```

---

### Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

#### Windows

```bash
venv\Scripts\activate
```

#### Linux/Mac

```bash
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Required Libraries

```bash
pip install flask
pip install PyPDF2
pip install python-docx
pip install pillow
pip install pytesseract
pip install pdf2image
pip install gtts
pip install gunicorn
```

---

# Running the Project

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

# Generate requirements.txt

```bash
pip freeze > requirements.txt
```

---

# Git Commands

Initialize Git:

```bash
git init
```

Add files:

```bash
git add .
```

Commit changes:

```bash
git commit -m "Initial commit"
```

Create the main branch:

```bash
git branch -M main
```

Connect the GitHub repository:

```bash
git remote add origin https://github.com/YOUR_USERNAME/legal-document-simplifier.git
```

Push the code:

```bash
git push -u origin main
```

Update the repository:

```bash
git add .
git commit -m "Updated project"
git push
```

---

# Deployment on Render

## Build Command

```bash
pip install -r requirements.txt
```

## Start Command

```bash
gunicorn app:app
```

Modify `app.py`:

```python
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

---

# Future Enhancements

- SpaCy-based NLP
- NLTK preprocessing
- Transformer-based summarization
- T5 Transformer model
- BART model
- PEGASUS summarization model
- Named Entity Recognition (NER)
- Legal clause classification
- Translation support
- AI chatbot integration

---

# Applications

- Legal Technology Platforms
- Contract Analysis Systems
- Government Policy Simplification
- Public Legal Awareness Tools
- Agreement and Contract Review Systems

---

# Author

**Parthasaradhi Nune**

Bachelor of Technology (B.Tech)

Computer Science and Engineering(Artificial Intelligence and Machine Learning)
