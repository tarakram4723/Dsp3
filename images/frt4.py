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


image_path = r"C:\images\Picturefom4.png"
image2=extract_text_from_image(image_path)
#print(type(image2))
txt=image2
print(txt) 

#solving the equation
x=sp.Symbol('x')
lines = txt.split("\n")
print(lines)
for line in lines:
    print(line)
    if "=" in line:
        txt1=line.replace("=",",")
        #print(txt1)
        lhs,rhs = txt1.split(",")
        lhs=lhs.replace("x","*x")
        p = sp.solveset(sp.Eq(eval(lhs),eval(rhs)),x)
        print(p)
    else:
        print("No Equations or Formulas found")
