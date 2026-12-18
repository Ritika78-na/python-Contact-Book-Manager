import json
import os

FILE="contacts.json"

def load_contacts():
    if os.path.exists(FILE):
        with open(FILE,"r")  as f:
            return json.load(f)
    return[]

def save_contacts(contacts):
    with open(FILE,"w")  as f:
        json.dump(contacts,f)

def add_contacts():
    name=input("enter the name : ")
    phone=input("enter the phone number : ")
    email=input("enter the email : ")

    contact={"name ": name,"phone ": phone,"email ":email}

    contacts=load_contacts()
    contacts.append(contact)
    save_contacts(contacts)


    print("contact added successfully")

def view_contacts():
    contacts=load_contacts()
    if not contacts:
        print("no contact added yet")
        return
    for i, c in enumerate(contacts,1):
        print(f"{i}.{c['name ']}\t{c['phone ']}\t{c['email ']}")

def search_contact():
    search=input("enter the name to search : ").lower()
    contacts=load_contacts()
    results=[]
    for c in contacts:
        if search in c["name "].lower():
            results.append(c)
            print(results)

    if results:
        print("search result")
        for c in results:
            print(c["name "],c["phone "],c["email "],sep=" ")
    else:
        print("no contacts found")




while True:
    print("-----------------Phone Book Manager--------------------")
    print("1. Add contact")
    print("2. View contact")
    print("3. Search contact")
    print("4. Exit")
    print("-------------------------------------------------------")

    c=input("enter your choice : ")
    if c=="1":
        add_contacts()
    elif c=="2":
        view_contacts()
    elif c=="3":
        search_contact()
    elif c=="4":
        break
    else:
        print("Invalid Choice, try again")



