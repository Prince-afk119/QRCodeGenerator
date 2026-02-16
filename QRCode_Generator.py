import qrcode

url = input("Enter a url: ")
file_path = "C:\\Users\\mypc\\Downloads\\QRCODE.png"
qr = qrcode.QRCode()
qr.add_data(url)
img = qr.make_image()
img.save(file_path)
print("Generated!")  