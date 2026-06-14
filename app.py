import re
import io
import cv2
import docx
import PyPDF2
import numpy as np
import pytesseract
import spacy
from flask import Flask, render_template, request, send_file, jsonify
from pdf2image import convert_from_bytes
from deep_translator import GoogleTranslator
from gtts import gTTS

app = Flask(__name__)

# Update this to your local Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load NLP for location detection
try:
    nlp = spacy.load("en_core_web_sm")
except:
    nlp = None

def extract_contact_info(text):
    """Finds emails, phones, and locations (GPE/FAC)"""
    emails = list(set(re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)))
    phones = list(set(re.findall(r'[\+\(]?[1-9][0-9 .\-\(\)]{8,}[0-9]', text)))
    
    locations = []
    if nlp:
        doc = nlp(text)
        # GPE = Countries/Cities/States, FAC = Buildings/Airports
        locations = list(set([ent.text for ent in doc.ents if ent.label_ in ["GPE", "FAC", "LOC"]]))
    
    return {"emails": emails, "phones": phones, "locations": locations}

def get_smart_summary(text):
    sentences = text.split('.')
    obs = [s.strip() for s in sentences if any(k in s.lower() for k in ["must", "shall", "agree", "rules"])]
    fins = [s.strip() for s in sentences if any(k in s.lower() for k in ["$", "cost", "payment", "fee"])]
    return {"obligations": obs[:2], "financials": fins[:2]}

def read_file(file):
    name = file.filename.lower()
    try:
        if name.endswith(".pdf"):
            reader = PyPDF2.PdfReader(file)
            text = "".join([p.extract_text() or "" for p in reader.pages])
            if len(text.strip()) < 50:
                file.seek(0)
                images = convert_from_bytes(file.read())
                text = "".join([pytesseract.image_to_string(img) for img in images])
            return text
        elif name.endswith((".png", ".jpg", ".jpeg")):
            file_bytes = np.frombuffer(file.read(), np.uint8)
            img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
            return pytesseract.image_to_string(img)
        elif name.endswith(".docx"):
            doc = docx.Document(file)
            return "\n".join([p.text for p in doc.paragraphs])
    except:
        return ""
    return ""

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/analyze', methods=['POST'])
def analyze():
    pasted_text = request.form.get('text', '').strip()
    file = request.files.get('file')
    text = pasted_text if pasted_text else read_file(file)
    if not text: return "Error: No text found", 400
    
    summary = get_smart_summary(text)
    details = extract_contact_info(text)
    return render_template("result.html", summary=summary, details=details)

@app.route('/translate', methods=['POST'])
def translate():
    data = request.json
    translated = GoogleTranslator(source='auto', target=data['lang']).translate(data['text'])
    return jsonify({"translated_text": translated})

@app.route('/speak', methods=['POST'])
def speak():
    data = request.json
    tts = gTTS(text=data['text'], lang=data['lang'])
    audio_io = io.BytesIO()
    tts.write_to_fp(audio_io)
    audio_io.seek(0)
    return send_file(audio_io, mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(debug=True)