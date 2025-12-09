# Simple ATM Machine simulator

# Function to Verify user PIN
def verify_pin(correct_pin):
    entered_pin = input("Enter your ATM PIN: ").strip()
    return entered_pin == correct_pin


# Function to Check balance
def check_balance(balance):
    print(f"\nYour current balance is: Rs {balance}\n")


# Function to Deposit money
def deposit(balance):
    amount = input("Enter amount to deposit: ")

    if not amount.isdigit():
        print("Invalid amount!")
        return balance

    amount = int(amount)
    if amount <= 0:
        print("Amount must be greater than 0!")
        return balance

    balance += amount
    print(f"Successfully deposited Rs {amount}")
    return balance


# Function to Withdraw money
def withdraw(balance):
    amount = input("Enter amount to withdraw: ")

    if not amount.isdigit():
        print("Invalid amount!")
        return balance

    amount = int(amount)
    if amount <= 0:
        print("Amount must be greater than 0!")
        return balance

    if amount > balance:
        print("Not enough balance!")
        return balance

    balance -= amount
    print(f"Successfully withdrew Rs {amount}")
    return balance


# Function to Display ATM menu
def show_menu():
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")


# main function
def main():
    balance = 10000 
    pin = "1234"

    print("===== Welcome to Python ATM =====\n")

    # Ask PIN until correct
    while True:
        if verify_pin(pin):
            print("PIN verified successfully!\n")
            break
        else:
            print("Incorrect PIN. Try again!\n")

    while True:
        show_menu()
        choice = input("Choose an option (1-4): ")

        if choice == "1":
            check_balance(balance)

        elif choice == "2":
            balance = deposit(balance)

        elif choice == "3":
            balance = withdraw(balance)

        elif choice == "4":
            print("\nThank you for using our ATM!")
            break

        else:
            print("Enter a valid number from 1 to 4")


if __name__ == '__main__':
    main()