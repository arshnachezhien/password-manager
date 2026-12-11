from tkinter import *
import secrets
import string
import json
from tkinter import messagebox
import base64
import os
import hashlib
from cryptography.fernet import Fernet
from tkinter import simpledialog
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.fernet import InvalidToken
def get_cipher(master_password):
    salt_file = "salt.key"

    if os.path.exists(salt_file):
        with open(salt_file, "rb") as file:
            salt = file.read()
    else:
        salt = os.urandom(16)
        with open(salt_file, "wb") as file:
            file.write(salt)

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=600000,
    )

    key = base64.urlsafe_b64encode(
        kdf.derive(master_password.encode())
    )

    return Fernet(key)

window = Tk()
window.withdraw()
master_password = simpledialog.askstring(
    "Master Password",
    "Enter your master password:",
    show="*"
)

if not master_password:
    window.destroy()
    raise SystemExit

cipher = get_cipher(master_password)
try:
    with open("master_check.txt", "rb") as file:
        encrypted_check = file.read()

    cipher.decrypt(encrypted_check)

except FileNotFoundError:
    with open("master_check.txt", "wb") as file:
        file.write(cipher.encrypt(b"Password Manager Check"))

except InvalidToken:
    messagebox.showerror(
        "Error",
        "Incorrect master password!"
    )
    window.destroy()
    raise SystemExit
window.deiconify()

def generate_password():
    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation

    all_characters = letters + numbers + symbols

    password = "".join(
        secrets.choice(all_characters) for _ in range(12)
    )

    password_entry.delete(0, END)
    password_entry.insert(0, password)

def save_password():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    if not website or not email or not password:
        messagebox.showwarning(
            "Missing Information",
            "Please fill in all fields!"
        )
        return

    new_data = {
        website: {
            "email": cipher.encrypt(email.encode()).decode(),
            "password": cipher.encrypt(password.encode()).decode()
        }
    }


    try:
        with open("data.json", "r") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        data = {}

    data.update(new_data)

    with open("data.json", "w") as data_file:
        json.dump(data, data_file, indent=4)

    website_entry.delete(0, END)
    password_entry.delete(0, END)
    messagebox.showinfo(
        title="Success",
        message="Your password has been saved!"
    )


def find_password():
    website = website_entry.get()

    try:
        with open("data.json", "r") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo("Error", "No data file found.")
        return

    if website in data:
        try:
            email = cipher.decrypt(
                data[website]["email"].encode()
            ).decode()

            password = cipher.decrypt(
                data[website]["password"].encode()
            ).decode()

        except InvalidToken:
            messagebox.showerror(
                "Error",
                "Incorrect master password!"
            )
            return

        messagebox.showinfo(
            title=website,
            message=f"Email: {email}\nPassword: {password}"
        )
    else:
        messagebox.showinfo(
            title="Error",
            message="No details for this website exist."
        )



window.title("Password Manager")
window.config(padx=50, pady=50, bg="white")
title_label = Label(
    text="Password Manager",
    bg="white",
    font=("Arial", 20, "bold")
)
title_label.grid(row=0, column=0, columnspan=3, pady=15)

# Website label
website_label = Label(
    text="Website:",
    bg="white",
    font=("Arial", 11)
)
website_label.grid(row=1, column=0, sticky="w", pady=5)

# Website input
website_entry = Entry(width=25)
website_entry.grid(row=1, column=1,pady=5)
search_button = Button(
    text="Search",
    command=find_password,
    bg="#D6EAF8",
    font=("Arial", 10)
)
search_button.grid(row=1, column=2)
website_entry.focus()
# Email/Username label
email_label = Label(
    text="Email/Username:",
    bg="white",
    font=("Arial", 11)
)
email_label.grid(row=2, column=0,sticky="w", pady=5)

# Email/Username input
email_entry = Entry(width=35)
email_entry.grid(row=2, column=1, columnspan=2, sticky="ew", pady=5)
# Password label
password_label = Label(
    text="Password:",
    bg="white",
    font=("Arial", 11)
)
password_label.grid(row=3, column=0,sticky="w", pady=5)

# Password input
password_entry = Entry(width=21, show="*")
password_entry.grid(row=3, column=1, sticky="ew", pady=5),
generate_button = Button(
    text="Generate Password",
    command=generate_password,
    bg="#D5F5E3",
    font=("Arial", 10)
)

generate_button.grid(row=3, column=2)
add_button = Button(
    text="Add",
    command=save_password,
    bg="#AED6F1",
    font=("Arial", 11, "bold")
)
add_button.grid(
    row=4,
    column=1,
    columnspan=2,
    sticky="ew",
    pady=15
)
window.mainloop()