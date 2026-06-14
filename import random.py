import random
import string

print("===== Password Generator =====")

# User Input
while True:
    try:
        length = int(input("Enter desired password length: "))
        if length < 4:
            print("Password length must be at least 4!")
        else:
            break
    except ValueError:
        print("Invalid! Enter a number only.")

print("\nChoose complexity:")
print("1. Simple   (letters only)")
print("2. Medium   (letters + numbers)")
print("3. Strong   (letters + numbers + symbols)")

while True:
    complexity = input("\nEnter your choice (1/2/3): ")
    if complexity in ['1', '2', '3']:
        break
    print("Invalid! Enter 1, 2, or 3.")

# Character sets
letters = string.ascii_letters          
digits  = string.digits                
symbols = string.punctuation            

if complexity == '1':
    characters = letters
elif complexity == '2':
    characters = letters + digits
else:
    characters = letters + digits + symbols

# Generate Password
password = ''.join(random.choice(characters) for _ in range(length))

# Display the Password
print(f"\n✅ Generated Password: {password}")
print(f"   Length            : {len(password)}")