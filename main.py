import tkinter as tk
from tkinter import messagebox
import base64

window = tk.Tk()
window.title("Secret Notes")
window.minsize(width=600, height=600)

photo = tk.PhotoImage(file="57b9205d-ee22-4d25-845a-a4900b383476_removalai_preview.png")

photo_label = tk.Label(window, image=photo)
photo_label.pack(pady=0)

title_label = tk.Label(text="Enter Your Title")
title_label.pack()

title_entry = tk.Entry(width=35)
title_entry.pack(pady=5)

secret_label = tk.Label(text="Enter Your Secret")
secret_label.pack()

text = tk.Text(width=35, height=12)
text.pack(pady=5)

key_label = tk.Label(text="Enter Master Key")
key_label.pack()

key_entry = tk.Entry(width=35, show="*")
key_entry.pack(pady=5)

def xor_encrypt_decrypt(message, key):
    result = []
    for i in range(len(message)):
        current_char = message[i]
        key_char = key[i % len(key)]
        result.append(chr(ord(current_char) ^ ord(key_char)))
    return "".join(result)


def encrypt_message(message, key):
    encrypted = xor_encrypt_decrypt(message, key)
    encoded = base64.b64encode(encrypted.encode("utf-8")).decode("utf-8")
    return encoded


def decrypt_message(encoded_message, key):
    try:
        decoded = base64.b64decode(encoded_message).decode("utf-8")
        decrypted = xor_encrypt_decrypt(decoded, key)
        return decrypted
    except:
        return None


def save_and_encrypt():
    title = title_entry.get()
    secret = text.get("1.0", tk.END).strip()
    master_key = key_entry.get()

    if title == "" or secret == "" or master_key == "":
        messagebox.showwarning(title="Warning", message="Please fill all fields!")
        return

    encrypted_secret = encrypt_message(secret, master_key)

    with open("mysecret.txt", "a", encoding="utf-8") as file:
        file.write(f"Title: {title}\n")
        file.write(f"Secret: {encrypted_secret}\n")
        file.write("-" * 40 + "\n")

    text.delete("1.0", tk.END)
    key_entry.delete(0, tk.END)
    title_entry.delete(0, tk.END)

    messagebox.showinfo(title="Success", message="Your secret has been encrypted and saved!")

def decrypt_note():
    encrypted_text = text.get("1.0", tk.END).strip()
    master_key = key_entry.get()

    if encrypted_text == "" or master_key == "":
        messagebox.showwarning(title="Warning", message="Please enter encrypted text and master key!")
        return

    decrypted = decrypt_message(encrypted_text, master_key)

    if decrypted is None:
        messagebox.showerror(title="Error", message="Decryption failed!")
        return

    text.delete("1.0", tk.END)
    text.insert("1.0", decrypted)


save_button = tk.Button(text="Save & Encrypt", command=save_and_encrypt)
save_button.pack(pady=8)

decrypt_button = tk.Button(text="Decrypt", command=decrypt_note)
decrypt_button.pack(pady=5)

window.mainloop()