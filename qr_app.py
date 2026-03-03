import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import qrcode
import os

current_qr_img = None

def generate_qr():
    global current_qr_img
    url = url_entry.get().strip()
    if not url:
        messagebox.showerror("Error", "Please enter a URL")
        return
    
    try:
        # Generate QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        qr.add_data(url)
        qr.make(fit=True)

        # Create an image from the QR Code instance
        current_qr_img = qr.make_image(fill_color="black", back_color="white")
        
        # Display the image in GUI
        display_img = current_qr_img.resize((250, 250))
        img_tk = ImageTk.PhotoImage(image=display_img)
        qr_label.config(image=img_tk)
        qr_label.image = img_tk  # Keep a reference
        
        status_label.config(text="QR Code Generated!", fg="blue")
    
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate QR code:\n{e}")

def save_qr():
    if current_qr_img is None:
        messagebox.showwarning("Warning", "Generate a QR code first!")
        return
        
    try:
        save_path = "qrcode.png"
        current_qr_img.save(save_path)
        status_label.config(text=f"Success! Saved as:\n{os.path.abspath(save_path)}", fg="green")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save image:\n{e}")

# Setup main window
root = tk.Tk()
root.title("QR Code Generator")
root.geometry("400x600")
root.configure(padx=20, pady=20)

# Title Label
title_label = tk.Label(root, text="QR Code Generator", font=("Helvetica", 18, "bold"))
title_label.pack(pady=(0, 20))

# Instruction Label
instruction_label = tk.Label(root, text="Enter a URL or text below:", font=("Helvetica", 12))
instruction_label.pack(anchor="w")

# URL Entry
url_entry = tk.Entry(root, width=40, font=("Helvetica", 14))
url_entry.pack(pady=10, fill="x")

# Generate Button
generate_btn = tk.Button(root, text="Generate QR Code", font=("Helvetica", 12, "bold"), bg="#4CAF50", command=generate_qr)
generate_btn.pack(pady=5, fill="x")

# Save Button
save_btn = tk.Button(root, text="Save QR Code", font=("Helvetica", 12, "bold"), bg="#2196F3", command=save_qr)
save_btn.pack(pady=5, fill="x")

# Label to display the QR Code image
qr_label = tk.Label(root)
qr_label.pack(pady=10)

# Status Label to show success/error message
status_label = tk.Label(root, text="", font=("Helvetica", 10), justify="center")
status_label.pack(pady=10)

root.mainloop()
