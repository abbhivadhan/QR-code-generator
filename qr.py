import qrcode
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import re
import webbrowser


# preview th URL
def preview_in_browser(url):
    try:
        webbrowser.open(url)
    except Exception as e:
        print(f"Failed to preview: {e}")

# Function to generate QR code
def generate_qr():
    data = entry.get()
    if data.strip() == "":
        messagebox.showwarning("Input Error", "Please enter some text or a URL.")
        return
        
    qr = qrcode.make(data)
    qr_path = "my_qrcode.png"
    qr.save(qr_path)

    img = Image.open(qr_path)
    img = img.resize((200, 200))
    qr_img = ImageTk.PhotoImage(img)

    qr_label.config(image=qr_img)
    qr_label.image = qr_img

    save_button.config(state=NORMAL)
    
    preview_in_browser(data)

def save_qr():
    raw_text = entry.get()
    # Replace all invalid filename characters with underscores
    filename = re.sub(r'[\\/*?:"<>|]', "_", raw_text.strip())[:20] + ".png"
    
    try:
        os.rename("my_qrcode.png", filename)
        messagebox.showinfo("Success", f"QR Code saved as {filename}")
    except FileNotFoundError:
        messagebox.showerror("Error", "QR Code file not found. Please generate it first.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save QR Code: {str(e)}")

# ---------- UI SETUP ----------
root = Tk()
root.title("QR Code Generator")
root.geometry("420x450")
root.resizable(False, False)
root.configure(bg="#000000")  # Dark background

# Header Label
Label(root, text="📱QR Code Generator", font=("Helvetica", 18, "bold"), bg="#000000", fg="#ffffff").pack(pady=15)

# Input label and field
Label(root, text="Enter Text or URL:", font=("Arial", 12), bg="#000000", fg="#f1f1f1").pack(pady=5)
entry = Entry(root, font=("Arial", 12), width=35, bg="#000000", fg="#ffffff", insertbackground="#ffffff", relief=FLAT)
entry.pack(pady=5, ipady=5)
entry.insert(0, "")

# Generate button
Button(root,
       text="Generate QR Code",
       command=generate_qr,
       font=("Arial", 12, "bold"),
       bg="#4CAF50",
       fg="#000000",
       activebackground="#45a049",
       cursor="hand2",
       relief=FLAT,
       padx=10,
       pady=5).pack(pady=12)

# QR code display
qr_label = Label(root, bg="#000000")
qr_label.pack(pady=10)

# Save button
save_button = Button(root,
                     text="Save QR Code",
                     command=save_qr,
                     font=("Arial", 12, "bold"),
                     bg="#03A9F4",
                     fg="#000000",
                     activebackground="#0288D1",
                     cursor="hand2",
                     relief=FLAT,
                     padx=10,
                     pady=5)
save_button.pack(pady=5)

# Run the app
root.mainloop()
