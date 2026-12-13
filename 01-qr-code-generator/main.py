#!pip install 'qrcode[pil]'  # remove comment to install in case you get an error
import qrcode  # Third-party library: creates QR images
text = input("Enter a URL or text: ")  # Built-in input() reads text
qr_image = qrcode.make(text)  # Library function converts text into a QR image
qr_image.save("my_qrcode.png")  # Library method saves the image
print("Saved my_qrcode.png")  # Built-in print() displays a message
