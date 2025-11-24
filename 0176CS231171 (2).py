users = {}
logged_user = ''
logged = False

def register():
    global users
    username = input("Enter username: ")
    if username in users:
        print("Username already exists.")
        return
    password = input("Enter password: ")
    email = input("Enter email: ")
    users[username] = {
        'password': password,
        'email': email,
    }
    print("Registration successful!")

def login():
    global logged_user, logged
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username in users and users[username]['password'] == password:
        logged_user = username
        logged = True
        print(f"Login successful! Welcome, {username}.")
    else:
        print("Invalid username or password.")

def show_profile():
    global users, logged_user, logged
    if not logged:
        print("No user is currently logged in.")
        return
    print("Profile Details:")
    for key, value in users[logged_user].items():
        print(f"{key}: {value}")

def update_profile():
    global users, logged_user, logged
    if not logged:
        print("No user is currently logged in.")
        return
    print("Update Profile:")
    new_email = input("Enter new email: ")
    users[logged_user]['email'] = new_email
    print("Profile updated successfully.")

def logout():
    global logged_user, logged
    logged_user = ''
    logged = False
    print("You have been logged out.")

def terminate():
    print("Goodbye!")
    exit()

def main():
    print("Welcome in LNCT")
    while True:
        response = input('''
Choose option:
1. Registration
2. Login
3. Profile
4. Update profile
5. Logout
6. Exit

Select option 1/2/3/4/5/6: ''')

        if response == '1':
            register()
        elif response == '2':
            login()
        elif response == '3':
            show_profile()
        elif response == '4':
            update_profile()
        elif response == '5':
            logout()
        elif response == '6':
            terminate()
        else:
            print("Invalid Choice, Please select correct option")

if __name__ == "__main__":
    main()
