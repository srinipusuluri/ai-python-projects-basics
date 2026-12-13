#!pip install python-barcode Pillow  # remove comment to install in case you get an error
import barcode  # External barcode-generation library
from barcode.writer import ImageWriter  # Writer creates image output
value = input("Enter product code: ")  # Read barcode content
barcode_image = barcode.get("code128", value, writer=ImageWriter())  # Build Code 128 barcode
filename = barcode_image.save("my_barcode")  # Save PNG image
print("Saved:", filename)  # Display output filename
from IPython.display import display, Image  # Notebook display tools
display(Image(filename))  # Show barcode in Colab
