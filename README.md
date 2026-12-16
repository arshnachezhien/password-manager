# Password Manager 🔐

A desktop Password Manager built using Python and Tkinter. It helps users generate, save, and retrieve passwords securely using encryption.

## Features

- Generate strong random passwords.
- Save website names, usernames, and passwords.
- Encrypt saved credentials using Fernet encryption.
- Protect the application with a master password.
- Retrieve and decrypt saved credentials.
- Search for saved website details.
- User-friendly graphical interface.

## Technologies Used

- Python
- Tkinter
- Cryptography (Fernet)
- JSON
- PBKDF2HMAC

## Installation

1. Clone this repository:

   ```bash
  https://github.com/arshnachezhien/password-manager.git
   ```

2. Navigate to the project folder:

   ```bash
   cd PasswordManager
   ```

3. Install the required package:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   python main.py
   ```

## Security Notes

- A master password is required to access the application.
- Saved credentials are encrypted before being stored.
- Keep `salt.key`, `master_check.txt`, and `data.json` safe and private.
- Losing the master password or salt file may make saved credentials unrecoverable.
- This is an educational project and has not been independently security-audited. Do not use it as your primary password vault.

## What I Learned

- Building desktop applications with Tkinter.
- Working with JSON files.
- Generating secure random passwords.
- Implementing encryption and key derivation.
- Handling user input and error messages.
- Organizing a Python project.

## Author

Created as part of my Python learning journey.
