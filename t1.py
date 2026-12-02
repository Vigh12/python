print("hello world,I am Vighnesh")

a= 10
b=12
#voting criteria
if b > a :
    print("b greater than a")
else:
    print("a greater than b")

#bank_account
min_balance=2000
balance = 7000
withdrawl = int(input("Enter the amount to withdraw:"))

if withdrawl < 0:
     print("Invalid withdrawal amount")
elif balance <min_balance:
    print("Your balance is below the minimum balance")
elif balance-withdrawl < min_balance:
        print("Insufficient Balance")
else:
    balance = balance-withdrawl
    print("Transaction Successful")
    print("Your Current Balance is:",balance)




a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division ")


user_choice= int(input("Enter your choice of operation (1-4):"))


if user_choice == 1:
    print("Result:", a+b)
elif user_choice == 2:
    print("Result:", a-b)
elif user_choice == 3:
    print("Result:", a*b)
elif user_choice == 4:
    print("Result:", a/b)
else: 
    print("Invalid choice")