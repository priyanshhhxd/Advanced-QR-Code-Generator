import tkinter as tk
from tkinter import messagebox
from qr_generator import generate_qr


def create_qr():
    data = entry.get()

    if not data:
        messagebox.showerror("Error", "Please enter text or URL")
        return

    generate_qr(data, "gui_qr.png")
    messagebox.showinfo("Success", "QR Code Generated!")


app = tk.Tk()
app.title("QR Code Generator")
app.geometry("400x200")

label = tk.Label(app, text="Enter Text or URL:")
label.pack(pady=10)

entry = tk.Entry(app, width=40)
entry.pack(pady=5)
btn = tk.Button(app, text="Generate QR", command=create_qr)
btn.pack(pady=20)

app.mainloop()
