import json

logins = dict()

def load_logins():
    global logins
    with open("login_password.json", "r") as file:
        logins = json.load(file)

def save_logins():
    with open("login_password.json", "w") as file:
        json.dump(logins, file)

def add_login(login, password):
    logins[login] = password
    print("Login and password added!")

def main():
    load_logins()
    login = input("Enter login: ")
    password = input("Enter password: ")
    add_login(login, password)
    save_logins()

main()
