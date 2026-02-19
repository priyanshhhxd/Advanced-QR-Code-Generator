print("Advanced QR Code Generator")
print("1. Basic QR")
print("2. Logo QR")
print("3. Bulk QR")
print("4. GUI App")

choice = input("Select option: ")

if choice == "1":
    from qr_generator import generate_qr
    data = input("Enter text: ")
    generate_qr(data)

elif choice == "2":
    from logo_qr import generate_logo_qr
    data = input("Enter text: ")
    logo = input("Enter logo path: ")
    generate_logo_qr(data, logo)

elif choice == "3":
    from bulk_qr import bulk_generate
    path = input("Enter CSV path: ")
    bulk_generate(path)
elif choice == "4":
    import gui_app

else:
    print("Invalid choice")