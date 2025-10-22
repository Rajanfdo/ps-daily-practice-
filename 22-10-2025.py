1 .sentence = "Emma-is-a-data-scientist"

words = sentence.split('-')
for word in words:
    print(word)

2. text = "HelloWorld"

reversed_text = text[::-1]
print(reversed_text)


3. text = "Hello World"
count = 0

for char in text:
    if char in "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ":
        count += 1
print(count)

5. password = input("Enter password: ")

if len(password) >= 8 and any(char in "!@#$%^&*-!" for char in password):
    print("Password is strong")
else:
    print("Password is not strong")


LEVEL 2 :

1 . rainfall = float(input("Enter the expected rainfall (in mm): "))

if 0 <= rainfall <= 15:
    alert = "GREEN"
    message = "No warning, light rain expected."
elif 16 <= rainfall <= 64:
    alert = "YELLOW"
    message = "Be updated – moderate rain expected."
elif 65 <= rainfall <= 115:
    alert = "ORANGE"
    message = "Be prepared – heavy rain expected."
elif rainfall >= 116:
    alert = "RED"
    message = "Take action – extremely heavy rain expected."
else:
    alert = "INVALID"
    message = "Please enter a valid rainfall amount."

print("Alert:", alert)
print("Message:", message)



2 . num = int(input("Enter a number: "))

if num % 10 == 6:
    print("YES")
else:
    print("NO")