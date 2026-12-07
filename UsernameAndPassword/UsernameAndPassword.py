#UsernameAndPassword.py

"""This program reads a text file of usernames and passwords and then uses
that database to log in users."""

usernames = []
passwords = []

with open("usernamesAndPasswords.txt", mode = "r") as userAndpass:
    for i in userAndpass:
        username, password = i.split()
        usernames += [username]
        passwords += [password]
        
user_name = str(input("Username: "))

if user_name in usernames:
    pass_word = str(input("Password: "))
    
    if pass_word in passwords:
        user = usernames.index(user_name)
        pass_W = passwords.index(pass_word)
    
if user_name not in usernames:
    print(f"{user_name} is not found.")
    
elif pass_word not in passwords:
    print("Invalid password.")
    
elif user == pass_W:
    print("login successful")
    
else:
    print("Username and Password do not match.")





