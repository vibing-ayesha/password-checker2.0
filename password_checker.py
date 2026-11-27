password = input("Enter a password: ")
score = 0

if len(password) >= 8:
    score = score + 20
if len(password) >= 12:
    score = score + 20

has_upper = False
has_digit = False
has_symbol = False

for ch in password:
    if ch.isupper():
        has_upper = True
    if ch.isdigit():
        has_digit = True
    if not ch.isalnum():
        has_symbol = True

if has_upper:
    score = score + 20
if has_digit:
    score = score + 20
if has_symbol:
    score = score + 20

print("Score:", score, "/ 100")
if score >= 80:
    print("Very strong")
elif score >= 50:
    print("Okay")
else:
    print("Weak")