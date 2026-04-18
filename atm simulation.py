balance = 10000
transactions = []

def check_balance():
    print(f"\nYour current balance is: ₹{balance}")

def withdraw():
    global balance
    amount = int(input("Enter amount to withdraw: ₹"))
    
    if amount <= 0:
        print("Invalid amount!")
    elif amount > balance:
        print("Insufficient balance!")
    else:
        balance -= amount
        transactions.append(f"Withdrawn: ₹{amount}")
        print(f"₹{amount} withdrawn successfully.")

def deposit():
    global balance
    amount = int(input("Enter amount to deposit: ₹"))
    
    if amount <= 0:
        print("Invalid amount!")
    else:
        balance += amount
        transactions.append(f"Deposited: ₹{amount}")
        print(f"₹{amount} deposited successfully.")

def mini_statement():
    print("\n--- Mini Statement ---")
    if not transactions:
        print("No transactions yet.")
    else:
        for t in transactions:
            print(t)

def menu():
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Withdraw Money")
    print("3. Deposit Money")
    print("4. Mini Statement")
    print("5. Exit")

while True:
    menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        check_balance()
    elif choice == "2":
        withdraw()
    elif choice == "3":
        deposit()
    elif choice == "4":
        mini_statement()
    elif choice == "5":
        print("Thank you for using ATM!")
        break
    else:
        print("Invalid choice! Please try again.")