balance=0
isRunning = True
while isRunning:
    print("1.Deposit")
    print("2.Withdraw")
    print("3.Check Balance")
    print("4.Quit")
    user_choice= int(input("Enter your choice of operation (1-3):"))

    if user_choice == 1:
        deposit_amount= int(input("Enter the amount to deposit:"))
        balance = balance + deposit_amount
        print("Transaction Successful")
        print("Your Current Balance is:", balance)
    elif user_choice == 2:
        withdraw_amount = int(input("Enter the amount to withdraw:"))
        if withdraw_amount < 0:
            print("Invalid withdrawal amount")
        elif balance < withdraw_amount:
            print("Insufficient Balance")
        else:
            balance = balance - withdraw_amount
            print("Transaction Successful")
            print("Your Current Balance is:", balance)

    elif user_choice == 3:
        print("Your Current Balance is:", balance)
    elif user_choice == 4:
        isRunning = False
        print("Thank you for using the banking application.")