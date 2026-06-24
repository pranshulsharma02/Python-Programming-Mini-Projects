#############  PASSWORD GENERATORA AND VALIDATOR  ############
import random
import string

class PasswordError(Exception):
    pass

password = ''.join(random.choice(
    string.ascii_letters + string.digits + string.punctuation)
    for i in range(8))

print("Generated Password:", password)

p = password

try:
    if len(p) < 8:
        raise PasswordError("Password too short")

    if not any(ch.isdigit() for ch in p):
        raise PasswordError("Must contain a digit")

    print("Strong Password!")

except PasswordError as e:
    print("Error:", e)