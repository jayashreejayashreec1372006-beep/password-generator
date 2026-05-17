import random
import string
def generate_password(length,use_upper,use_digits,use_symbols):
    characters=string.ascii_lowercase
    if use_upper:
        characters +=string.ascii_uppercase
    if use_digits:
        characters+=string.digits
    if use_symbols:
        characters+="!@#$%^&*()"
    password=""
    for i in range(length):
        password+=random.choice(characters)
    return password
def get_strength(password):
    score=0
    if len(password)>+8:
        score+=1
    if any(c.isupper() for c in password):
        score+=1
    if any(c.isdigit() for c in password):
        score+=1
    if any(c in "!@#$%^&*()" for c in password):
        score+=1
    if score<=1:
        return "WEAK"
    elif score==2 or score==3:
        return "MEDIUM"
    else:
        return "STRONG"
print("Password generator")
length=int(input("Enter password length:"))
upper=input("include uppercase?(y/n):").lower()=="y"
digits=input("include numbers?(y/n):").lower()=="y"
symbols=input("include symbols?(y/n):").lower()=="y"
password=generate_password(length,upper,digits,symbols)
strength=get_strength(password)
print("\ngenerated password:",password)
print("strength:",strength)