import streamlit_authenticator as stauth

# List of plain text passwords
passwords = ["123", "abc"]

# Correct usage: pass a single list
hashed_passwords = stauth.Hasher(passwords).generate()

print(hashed_passwords)  # For demo if running standalone
