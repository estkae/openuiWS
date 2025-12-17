import pytesseract

# Setzen Sie den Pfad zu Ihrer Tesseract-Installation
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Versuchen Sie, die verfügbaren Sprachen zu erhalten
try:
    languages = pytesseract.get_languages(config='')
    print("Verfügbare Sprachen:", languages)
except Exception as e:
    print("Fehler beim Abrufen der Sprachen:", str(e))

# Drucken Sie den TESSDATA_PREFIX
import os
print("TESSDATA_PREFIX:", os.environ.get('TESSDATA_PREFIX', 'Nicht gesetzt'))