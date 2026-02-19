import csv
import qrcode
import os


def bulk_generate(csv_file):
    os.makedirs("bulk_qr", exist_ok=True)

    with open(csv_file, newline='') as file:
        reader = csv.reader(file)

        for i, row in enumerate(reader):
            data = row[0]
            img = qrcode.make(data)
            filename = f"bulk_qr/qr_{i+1}.png"
            img.save(filename)
            print(f"Saved: {filename}")


if __name__ == "__main__":
    csv_path = input("Enter CSV file path: ")
    bulk_generate(csv_path)