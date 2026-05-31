import random
import string

passwords = {}


try:
    with open ("password.txt", "r") as file:
        for line in file :
            website, pwd = line.strip().split(":")
            passwords[website] = pwd

except:
    pass

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&"
    password = " ".join ( random.choice(chars) for _ in range(8))
    return password

while True :
    print ("\n-------PERSONAL PASSWORD MANAGER APP------")
    print("1. save password")
    print("2. view password")
    print("3. genrate password")
    print("4. exit")

    choice = input ("enter your choice : ")

    if choice == "1":
        site = input ("enter tht webside:")
        pwd = input ("enter the password: ")

        passwords[site] = pwd

        with open ("passwords.txt","a") as file:
            file.write(f"{site}:{pwd}\n")

        print("saved!")

    elif choice == "2":
        if not passwords:
            print("no data")

        else:
            for site,pwd in passwords.items():
                print(site, ":", pwd)

    elif choice == "3":
        print ("generate password" , generate_password())

    elif choice == "4":
            print ("ok bye")
            break
    
    else:
        print ("invalid input")
 
    
   
