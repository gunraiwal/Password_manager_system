import random
import string

passwords = {}

try:
    with open("passwords.txt", "r") as file:
        for line in file:
            website, password = line.strip().split(":")
            passwords[website] = pwd 
except:
    pass

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&"
    password = "".join(random.choice(chars) for _ in range(8))
    return password
while True:
    print("\n----------Personal Password Manager-------")
    print("1. Save Password")
    print("2. View Passwords")
    print("3. Generate Password")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        website = input("Enter website name: ")
        password = generate_password()
        passwords[website] = password
        with open("passwords.txt", "a") as file:
            file.write(f"{website}:{password}\n")
        print(f"Password for {website} is {password}\n")

    elif choice == '2':
        if not passwords:
            print("No passwords found.\n")
        else:
            for website, password in passwords.items():
                print(website, ":", password)

    elif choice == '3':
        print("Generated Password:", generate_password())

    elif choice == '4':
        print("ok bye..")
        break

    else:
        print("Invalid input\n")

