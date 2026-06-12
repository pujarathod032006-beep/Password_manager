import random
import string

password={}
def generate_password(Length):
    characters=string.ascii_letters + string.digits + string.punctuation
    password=''.join(random.choice(characters) for i in range(Length))
    return password
try:
     with open("password.txt","r") as file:
        for line in file:
            website,pwd=line.strip().split(":")
            password[website]=pwd
except:
    pass
while True:
    print("\n----Password Manager Application-----")

    print("1.Generate password")
    print("2.view password")
    print("3.Generate password for a website")
    print("4.Exit")
    choice=int(input("Enter your choice:"))
    if choice==1:
        site=input("Enter the website name:")
        pwd=input("Enter the password:")
        password[site]=pwd
        with open("password.txt","a") as file:
            file.write(f"{site}:{pwd}\n")
            print("password saved successfully!")
    elif choice==2:
        if not password:
            print("No password found")
        else:
            for site,pwd in password.items():
                print(f"website:{site},password:{pwd}")
    elif choice==3:
        print(f"generate_password: {generate_password(8)}")
    elif choice==4:
        print("Exiting the application...")
        break
    else:
        print("Invalid choice please try again")

