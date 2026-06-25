import database

def login(username,password):
    if username in database.users:
        if database.users[username] == password:
            return True
        
        return False