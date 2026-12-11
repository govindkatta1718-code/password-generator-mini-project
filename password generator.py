#PASSWORD GENERATOR
import secrets
import string
charecters = string.ascii_letters
charecters += string.digits + "!@#$%"
password = "".join(
    secrets.choice(charecters)
    for i in range(12)
)
print("Password",password)