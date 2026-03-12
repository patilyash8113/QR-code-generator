# A QR code is 2 d barcode that stores urls , it can store text, it can store contact information, it can store wifi cradentials, it can even stores small chunk of json

"""
we are going to use python liabrary qrcode and covert url to qr
"""
import qrcode #this import qrcode liabrary

URL=input("Enter your URL: ") #it ask user to enter the url
filename=input("Filename you want to save it as: ") #it ask user to enter filename he or se wants to save .
if not (filename.endswith(".png")): # Check if the filename ends with ".png" # If the user did not type ".png", the program will automatically add it
    filename=filename + ".png"  #it stores file name + ".png".

img=qrcode.make(URL) #it say qrcode that make this url to qrcode and we store it in img variable
img.save(filename) # this line say save the image in filename the user enter
