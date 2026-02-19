import qrcode
from PIL import Image


def generate_logo_qr(data, logo_path, filename="logo_qr.png"):
    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_H
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white").convert('RGB')

    logo = Image.open(logo_path)

    # Resize logo
    basewidth = 100
    wpercent = (basewidth / float(logo.size[0]))
    hsize = int((float(logo.size[1]) * float(wpercent)))
    logo = logo.resize((basewidth, hsize))
 # Position logo
    pos = ((img.size[0] - logo.size[0]) // 2,
           (img.size[1] - logo.size[1]) // 2)

    img.paste(logo, pos)
    img.save(filename)

    print(f"Logo QR saved as {filename}")


if __name__ == "__main__":
    data = input("Enter text or URL: ")
    logo_path = input("Enter logo image path: ")
    generate_logo_qr(data, logo_path)