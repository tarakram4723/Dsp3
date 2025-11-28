import os
import cv2
import pytesseract
from PIL import Image
import sympy as sp 


from prettytable import PrettyTable



# Configure pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'  # Update with your path

def extract_text_from_image(image_path):
    """Extract text from image using pytesseract"""
    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img)
        return text.strip()
    except Exception as e:
        return f"Error extracting text: {e}"

image_path = r"C:\\python_sep\\Picturefom.png"
image2=extract_text_from_image(image_path)
print(type(image2))
txt=image2.replace("=" ,",")
print(txt) 
#solving the equation

x=sp.Symbol('x')

lhs,rhs = txt.split(",")
lhs=lhs.replace("x","*x")
s=sp.sympify(lhs)
print(s)
print(lhs,rhs)
p = sp.solveset(sp.Eq(eval(lhs),eval(rhs)),x)
print(p)







