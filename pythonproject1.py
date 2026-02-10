balances = [10000, 15000, 20000, 25000]

print("Welcome to ATM")

customer = int(input("Enter Customer Number (1-4): ")) - 1

if customer < 0 or customer >= len(balances):
    print("Invalid Customer")
else:
    while True:
        print("\n----- ATM Menu -----")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Your Balance = Rs.", balances[customer])

        elif choice == 2:
            amount = float(input("Enter deposit amount: "))
            balances[customer] += amount
            print("Amount deposited successfully")
            print("Updated Balance = Rs.", balances[customer])

        elif choice == 3:
            amount = float(input("Enter withdraw amount: "))
            if amount <= balances[customer]:
                balances[customer] -= amount
                print("Please collect your cash")
                print("Remaining Balance = Rs.", balances[customer])
            else:
                print("Insufficient balance")

        elif choice == 4:
            print("Thank you for using ATM")
            break

        else:
            print("Invalid choice")
