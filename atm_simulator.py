
PIN = "1234"
balance = 5000

def check_balance():
    print("Current Balance:", balance)

def deposit():
    global balance
    amount = float(input("Enter deposit amount: "))

    if amount > 0:
        balance += amount
        print("Deposit successful")
    else:
        print("Invalid amount")

def withdraw():
    global balance
    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Invalid amount")
    elif amount <= balance:
        balance -= amount
        print("Withdrawal successful")
    else:
        print("Insufficient balance")

def atm():
    while True:
        print("\n--- ATM MENU ---")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            print("Thank you!")
            break
        else:
            print("Invalid choice")

entered_pin = input("Enter PIN: ")

if entered_pin == PIN:
    print("Login successful")
    atm()
else:
    print("Invalid PIN")
