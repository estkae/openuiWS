import easyocr

reader = easyocr.Reader(['de'])  # Für deutsche Texterkennung
result = reader.readtext('re.jpg')

for detection in result:
    print(detection[1])  # Gibt den erkannten Text aus
    