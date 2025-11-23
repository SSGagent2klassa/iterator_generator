from random import choice
from string import ascii_lowercase, ascii_uppercase
chars = ascii_lowercase + ascii_uppercase + "0123456789!?@#$*"
def generate_passwords():
    while True:
        password = ''.join(choice(chars) for _ in range(12))
        yield password


for i, password in enumerate(generate_passwords()):
    if i > 5:
        break
    print(password)