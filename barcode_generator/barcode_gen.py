import random
from barcode import EAN13
from barcode.writer import ImageWriter
from PIL import Image, ImageEnhance

number =str( random.randint(100000000000, 999999999999))
code= EAN13(number, writer=ImageWriter())

filename=code.save("barcode")
img=Image.open(filename)
img=ImageEnhance.Color(img).enhance(4)

img.show()