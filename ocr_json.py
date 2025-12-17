import json

# Angenommen, die Datenstruktur ist in einer Datei 'rechnung_daten.json' gespeichert
with open('Rechnungs_daten.json', 'r') as file:
    daten = json.load(file)

# Beispiele für den Zugriff auf verschiedene Felder:

# 1. Name des Unternehmens
print("Unternehmensname:", daten['unternehmen']['name'])

# 2. E-Mail-Adresse des Unternehmens
print("Unternehmens-E-Mail:", daten['unternehmen']['kontakt']['email'])

# 3. Name des Empfängers
print("Empfängername:", daten['empfaenger']['anrede'], daten['empfaenger']['name'])

# 4. Rechnungsbetrag
print("Rechnungsbetrag:", daten['rechnungsdaten']['betrag']['summe'], daten['rechnungsdaten']['betrag']['waehrung'])

# 5. Zahlungsfrist
print("Zahlbar bis:", daten['rechnungsdaten']['zahlbar_bis'])

# 6. Adresse des Rechnungsobjekts
print("Objekt-Adresse:", daten['rechnungsdaten']['objekt']['adresse'])

# 7. Alle Tochtergesellschaften auflisten
print("Tochtergesellschaften:")
for gesellschaft in daten['unternehmen']['tochtergesellschaften']:
    print("- ", gesellschaft)

# 8. Prüfen, ob eine bestimmte Information vorhanden ist
if 'umwelthinweis' in daten['zusatzinformationen']:
    print("Umwelthinweis:", daten['zusatzinformationen']['umwelthinweis'])

# 9. Nested Information abrufen
print("IBAN:", daten['rechnungsdaten']['bankverbindung']['iban'])

# 10. Mehrere Informationen kombinieren
print("Vollständige Empfängeradresse:", 
      f"{daten['empfaenger']['name']}, {daten['empfaenger']['adresse']['strasse']}, {daten['empfaenger']['adresse']['ort']}")