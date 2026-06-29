from cavity_scanner import analyze_image
from PIL import Image

img = Image.open("test.jpg")

result = analyze_image(img)

print(result)