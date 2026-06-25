# Make the bank.py module and write the deposit () and withdraw() function

balance = 10000

def deposit(amount):
    global balance
    balance += amount
    print("Deposited:",amount)
    print("Current Balance:",balance)

def withdraw(amount):
    global balance

    if amount <= balance:
        balance -= amount
        print("Withdraw:",amount)
        print("Current Balance",balance)

    else:
        print("Insufficient Balance")
