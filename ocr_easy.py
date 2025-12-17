import easyocr
# Create an OCR reader object
reader = easyocr.Reader(['de'])
# Read text from an image
result = reader.readtext('re.jpg')
# Print the extracted text
for detection in result:
    print(detection[1])