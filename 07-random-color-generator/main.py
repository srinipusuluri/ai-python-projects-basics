import random  # Standard-library random module
from IPython.display import HTML, display  # Colab display helpers
red = random.randint(0, 255)  # randint() chooses an integer in the range
green = random.randint(0, 255)
blue = random.randint(0, 255)
hex_color = "#{:02X}{:02X}{:02X}".format(red, green, blue)  # format() builds HEX text
print("HEX color:", hex_color)  # Display the code
display(HTML('<div style="padding:30px;background:' + hex_color + ';color:white">Color preview</div>'))  # Show swatch
