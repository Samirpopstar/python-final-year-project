## ATM Machine Simulator

This project is a basic ATM simulator that runs in the command line. It lets the user log in with a PIN, check their balance, deposit or withdraw money and exit the system. Each part of the program is handled by a separate function to keep things organized and easy to understand.

## DISCLAIMER
ATM PIN: 1234 (Use this pin when asked to enter the pin which is in main function to verify the user's pin number)

## Functions

1. `verify_pin(correct_pin)`:
   This function asks the user to enter their PIN and checks if it matches the correct one. If it does, the user can continue else they’re asked to try again.

2. `check_balance(balance)`: This function simply shows the user their current account balance.

3. `deposit(balance)`: This function lets the user add money to their account. It checks if the entered amount is valid and if everything is good then it will update the balance.

4. `withdraw(balance)`:This function allows the user to take money out. It makes sure the amount is valid and that the user has enough funds before updating the balance.

5. `show_menu()`: This function displays the available options like checking balance, depositing, withdrawing, or exiting so the user knows what options they have to choose from.

6. `main()`: The main function runs the whole ATM system. It asks for the PIN, shows the menu in a loop, and calls the other functions based on what the user chooses until they decide to exit.
