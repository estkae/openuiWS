import pytesseract
import os
os.environ['TESSDATA_PREFIX'] = r'C:\Program Files\Tesseract-OCR\tessdata'
# OCR an einem Bild durchführen
# Sprache einstellen (Standard ist Englisch)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
#text = pytesseract.image_to_string('Page1.jpg')
tessdata_dir_config = r'--tessdata-dir "C:\Program Files\Tesseract-OCR\tessdata"'
print(tessdata_dir_config)
text = pytesseract.image_to_string('Page1.jpg', config=tessdata_dir_config)
print(text)