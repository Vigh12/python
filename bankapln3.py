balance = 0

def deposit(amount):
    global balance
    balance += amount
    print("Transaction Successful")
    print("Your Current Balance is:", balance)
def withdraw(amount):
    global balance
    if amount < 0:
        print("Invalid withdrawal amount")
    elif balance < amount:
        print("Insufficient Balance")
    else:
        balance -= amount
        print("Transaction Successful")
        print("Your Current Balance is:", balance)
def check_balance():
    print("Your Current Balance is:", balance)

while True:
    print("1.Deposit")
    print("2.Withdraw")
    print("3.Check Balance")
    print("4.Quit")
    try:
            user_choice = int(input("Enter your choice of operation (1-4):"))
    
            if user_choice == 1:
                deposit_amount = int(input("Enter the amount to deposit:"))
                deposit(deposit_amount)
            elif user_choice == 2:
                withdraw_amount = int(input("Enter the amount to withdraw:"))
                withdraw(withdraw_amount)
            elif user_choice == 3:
                check_balance()
            elif user_choice == 4:
                print("Thank you for using the banking application.")
                break
            else:
                print("Invalid choice. Please try again.")

    except ValueError:
        print("Invalid input. Please enter a valid number.")
            

    