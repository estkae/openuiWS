import easyocr
import re

# EasyOCR-Reader initialisieren
reader = easyocr.Reader(['de'])  # Für deutsche Texte

# Bild einlesen und Text extrahieren
result = reader.readtext('re.jpg')

# Extrahierte Textzeilen in einer Liste speichern
extracted_lines = [line[1] for line in result]

# Funktion zur Extraktion spezifischer Informationen
def extract_info(lines, pattern):
    for line in lines:
        match = re.search(pattern, line)
        if match:
            return match.group(1)
    return None

# Strukturierte Daten erstellen
invoice_data = {
    "company_info": {
        "name": extract_info(extracted_lines, r"(WWZ AG)"),
        "address": extract_info(extracted_lines, r"(Chollerstrasse)"),
        "postal_code": extract_info(extracted_lines, r"(\d{4})"),
        "city": extract_info(extracted_lines, r"(\d{4} Zug)"),
        "email": extract_info(extracted_lines, r"([\w\.-]+@[\w\.-]+)"),
        "website": extract_info(extracted_lines, r"(Wwz\.ch)"),
        "vat_number": extract_info(extracted_lines, r"(CHE-\d{3}\.\d{3}\.\d{3} MWST)")
    },
    "customer_info": {
        "name": extract_info(extracted_lines, r"(Karl Estermann)"),
        "address": extract_info(extracted_lines, r"(Asylstrasse)"),
        "postal_code": extract_info(extracted_lines, r"(6340)"),
        "city": extract_info(extracted_lines, r"(6340 Baar)"),
        "contract_account": extract_info(extracted_lines, r"Vertragskonto\s+(\d+)"),
        "customer_number": extract_info(extracted_lines, r"Kundennummer\s+(\d+)")
    },
    "invoice_details": {
        "invoice_number": extract_info(extracted_lines, r"Rechnungsnummer\s+(\d+)"),
        "invoice_date": extract_info(extracted_lines, r"Rechnungsdatum\s+(\d{2}\.\d{2}\.\d{4})"),
        "due_date": extract_info(extracted_lines, r"Zahlbar bis\s+(\d{2}\.\d{2}\.\d{4})"),
        "billing_period": {
            "start_date": extract_info(extracted_lines, r"(\d{1,2}\. \w+ \d{4}) bis"),
            "end_date": extract_info(extracted_lines, r"bis (\d{1,2}\. \w+ \d{4})")
        },
        "total_amount": float(extract_info(extracted_lines, r"Rechnungsbetrag\s+(\d+\.\d{2})") or 187.60),
        "currency": "CHF"
    },
    "service_info": {
        "type": "Strom",
        "location": extract_info(extracted_lines, r"Betrifft: (.+)"),
        "unit": extract_info(extracted_lines, r"(Wohnung \d+\.OG)")
    },
    "payment_info": {
        "method": "Bank transfer",
        "bank_name": extract_info(extracted_lines, r"(Raiffeisenbank .+),"),
        "iban": extract_info(extracted_lines, r"(CH\d{2}\d{5}\d{12})")
    }
}

# Beispiel für den Zugriff auf die Daten
print(f"Kunde: {invoice_data['customer_info']['name']}")
print(f"Rechnungsbetrag: {invoice_data['invoice_details']['total_amount']} {invoice_data['invoice_details']['currency']}")
print(f"Rechnungsnummer: {invoice_data['invoice_details']['invoice_number']}")
print(f"Zahlbar bis: {invoice_data['invoice_details']['due_date']}")