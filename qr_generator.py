
import qrcode


def generate_qr(data, filename="qr_code.png", fill_color="black", back_color="white"):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    img.save(filename)

    print(f"QR Code saved as {filename}")


if __name__ == "__main__":
    text = input("Enter text or URL: ")
    generate_qr(text)