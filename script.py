# ATM System (Improved Version)

user_name = "Ali Hasnain"
pin = "1234"
balance = 10000
transactions = []


# Function to verify PIN with 3 attempts
def verify_pin():
    attempts = 3

    while attempts > 0:
        entered_pin = input("Enter your 4-digit PIN: ")

        if entered_pin == pin:
            return True
        else:
            attempts -= 1
            print(f"Incorrect PIN! Attempts left: {attempts}")

    print("Your card is blocked. Please contact bank.")
    return False


# Function to check balance
def check_balance():
    print(f"Your current balance is: {balance}")


# Function for withdrawal
def withdraw_cash():
    global balance

    amount = float(input("Enter amount: "))

    if amount <= balance:
        balance -= amount
        print(f"Collect your cash: {amount}")
        print(f"Remaining balance: {balance}")

        transactions.append(f"Withdraw: {amount}")

        receipt = input("Print receipt? (yes/no): ")
        if receipt.lower() == "yes":
            print(f"Receipt -> Withdraw: {amount}, Balance: {balance}")
    else:
        print("Insufficient balance.")


# Fast cash function
def fast_cash():
    global balance
    options = [100, 500, 1000, 5000]

    print("Fast Cash:")
    for i, amt in enumerate(options, 1):
        print(f"{i}. {amt}")

    choice = int(input("Select option: "))

    if 1 <= choice <= len(options):
        amount = options[choice - 1]

        if amount <= balance:
            balance -= amount
            print(f"Collect your cash: {amount}")
            print(f"Remaining balance: {balance}")

            transactions.append(f"Fast Cash: {amount}")
        else:
            print("Insufficient balance.")
    else:
        print("Invalid choice.")


# Function to change PIN (only 4 digits allowed, including 0 start)
def change_pin():
    global pin

    new_pin = input("Enter new 4-digit PIN: ")

    # Validation: must be exactly 4 digits
    if new_pin.isdigit() and len(new_pin) == 4:
        pin = new_pin
        print("PIN changed successfully.")
    else:
        print("Invalid PIN! Must be exactly 4 digits.")


# Mini statement
def mini_statement():
    print("\n--- Mini Statement ---")

    if len(transactions) == 0:
        print("No transactions yet.")
    else:
        for t in transactions[-5:]:
            print(t)

    print("----------------------")


# Main menu
def atm_menu():
    print(f"\nWelcome, {user_name}!")

    while True:
        print("\n1. Withdraw Cash")
        print("2. Balance Enquiry")
        print("3. Fast Cash")
        print("4. Mini Statement")
        print("5. Change PIN")
        print("6. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            withdraw_cash()

        elif choice == "2":
            check_balance()

        elif choice == "3":
            fast_cash()

        elif choice == "4":
            mini_statement()

        elif choice == "5":
            change_pin()

        elif choice == "6":
            print("Thank you for using ATM.")
            break

        else:
            print("Invalid option.")


# Start program
print("==== ATM MACHINE ====")

if verify_pin():
    atm_menu()