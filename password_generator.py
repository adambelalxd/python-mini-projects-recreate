import string
import random

password_rules = []
password = ""

# Letters

letters = string.ascii_letters
lowercase_letters = string.ascii_lowercase
uppercase_letters = string.ascii_uppercase

# Numbers

digits = string.digits
hex_digits = string.hexdigits
oct_digits = string.octdigits

# Punctuation

punctuation = string.punctuation

# Questioning what kind of password the user wants

pass_caps_or_no_caps_or_both = str(input("Do you want your password to be only uppercase/lowercase or both? (U/L/B): "))
pass_digits_or_hex_digits_or_oct_digits = str(input("Do you want the password to have digits, hex digits or octdigits? (D/H/O): "))
pass_punctuation = str(input("Do you want the password to have punctuation? (Y/N): "))

# Checking what the user answered for capital letters

if pass_caps_or_no_caps_or_both == "B" or pass_caps_or_no_caps_or_both == "b":
    password_rules.append("B")
elif pass_caps_or_no_caps_or_both == "U" or pass_caps_or_no_caps_or_both == "u":
    password_rules.append("U")
elif pass_caps_or_no_caps_or_both == "L" or pass_caps_or_no_caps_or_both == "l":
    password_rules.append("L")
else:
    print("Please choose an option from the list")

# Checking what the user answered for types of digits

if pass_digits_or_hex_digits_or_oct_digits == "D" or pass_digits_or_hex_digits_or_oct_digits == "d":
    password_rules.append("D")
elif pass_digits_or_hex_digits_or_oct_digits == "H" or pass_digits_or_hex_digits_or_oct_digits == "h":
    password_rules.append("H")
elif pass_digits_or_hex_digits_or_oct_digits == "O" or pass_digits_or_hex_digits_or_oct_digits == "o":
    password_rules.append("O")
else:
    print("Please choose an option from the list")

# Checking what the user answered for punctuation

if pass_punctuation == "Y" or pass_punctuation == "y":
    password_rules.append("Y")
elif pass_punctuation == "N" or pass_punctuation == "n":
    password_rules.append("N")
else:
    print("Please choose an option from the list")

# print(password_rules)

# Adding types of letters to the password

if "U" in password_rules:
    password = password + random.choice(uppercase_letters) + random.choice(uppercase_letters) + random.choice(uppercase_letters) + random.choice(uppercase_letters) + random.choice(uppercase_letters) + random.choice(uppercase_letters) + random.choice(uppercase_letters) + random.choice(uppercase_letters)
elif "L" in password_rules:
    password = password + random.choice(lowercase_letters) + random.choice(lowercase_letters) + random.choice(lowercase_letters) + random.choice(lowercase_letters) + random.choice(lowercase_letters) + random.choice(lowercase_letters) + random.choice(lowercase_letters) + random.choice(lowercase_letters)
elif "B" in password_rules:
    password = password + random.choice(letters) + random.choice(letters) + random.choice(letters) + random.choice(letters) + random.choice(letters) + random.choice(letters) + random.choice(letters) + random.choice(letters)

# Adding types of numbers to the password

if "D" in password_rules:
    password = password + random.choice(digits) + random.choice(digits) + random.choice(digits) + random.choice(digits) + random.choice(digits) + random.choice(digits) + random.choice(digits) + random.choice(digits)
elif "H" in password_rules:
    password = password + random.choice(hex_digits) + random.choice(hex_digits) + random.choice(hex_digits) + random.choice(hex_digits) + random.choice(hex_digits) + random.choice(hex_digits) + random.choice(hex_digits) + random.choice(hex_digits)
elif "O" in password_rules:
    password = password + random.choice(oct_digits) + random.choice(oct_digits) + random.choice(oct_digits) + random.choice(oct_digits) + random.choice(oct_digits) + random.choice(oct_digits) + random.choice(oct_digits) + random.choice(oct_digits)

# Adding punctuation to the password

if "Y" in password_rules:
    password = password + random.choice(punctuation) + random.choice(punctuation) + random.choice(punctuation) + random.choice(punctuation) + random.choice(punctuation) + random.choice(punctuation) + random.choice(punctuation) + random.choice(punctuation)
else:
    ""

# Makes the password 16 characters

password_list = list(password)
random.shuffle(password_list)
password = "".join(password_list)
password = password[0:8]
print(password)