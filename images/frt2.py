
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

image_path = r"C:\images\Pictureform3.png"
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


'''
import os
import pytesseract
from PIL import Image
import sympy as sp

# Configure pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'  # Update with your path

def extract_text_from_image(image_path):
    """Extract text from image using pytesseract."""
    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img)
        return text.strip()
    except Exception as e:
        return f"Error extracting text: {e}"

def process_equation(equation_text):
    """Process and solve the equation extracted from the image."""
    equation_text = equation_text.replace("=", ",")  # Replace '=' with ','
    
    try:
        lhs, rhs = equation_text.split(",")
        lhs = lhs.replace("x", "*x").strip()  # Replace 'x' and strip spaces
        rhs = rhs.strip()  # Strip spaces

        # Convert to sympy expressions
        lhs_expr = sp.sympify(lhs)
        rhs_expr = sp.sympify(rhs)

        # Solve the equation
        x = sp.Symbol('x')
        solution = sp.solveset(sp.Eq(lhs_expr, rhs_expr), x)
        return solution
    except Exception as e:
        return f"Error processing equation: {e}"

# Main execution
image_path = r"C:\images\Pictureform2.png"
extracted_text = extract_text_from_image(image_path)

if extracted_text:
    print("Extracted Text:", extracted_text)
    solution = process_equation(extracted_text)
    print("Solution:", solution)
else:
    print("No text extracted from the image.")


'''

