import cv2
import pytesseract
import re

def extract_text(image_path: str):

    image = cv2.imread(image_path)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    text = pytesseract.image_to_string(gray, lang="por")

    return text

def extract_pix_info(text: str):

    valor = None

    valor_match = re.search(r'(\d+[\.,]\d{2})', text)

    if valor_match:
        valor = valor_match.group(1)

    return {
        "valor": valor,
        "texto_extraido": text
    }