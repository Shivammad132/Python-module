import login

username = input("Enter The Name::::")
password = input("Enter The Password::::")

if login.login(username,password):
    print("Login Successfully")
else:
    print("Invalid username and password")

