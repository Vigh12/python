# def deco_example(func):
#     def wrapper():
#         print("Before the function call.")
#         func()
#         print("After the function call.")
#     return wrapper

# #syntax is like greet = decorator(greet).ddecorator calls
# #functions wrapper (user defined) and call greet

# @deco_example
# def greet():
#     print("Hello, World!")
# greet()


# def changecase(func):
#     def myinner():
#         return func().upper()
#     return myinner
# @changecase
# def myfucntion():
#     a=input("Enter your name:")

# print(myfucntion())
import random

print("Welcome to Rock-Paper-Scissors!\n")
print("Winning Rules:")
print("Rock vs Paper -> Paper wins")
print("Rock vs Scissors -> Rock wins")
print("Paper vs Scissors -> Scissors wins\n")

while True:
    print("Choose an option: \n1.Rock \n2.paper \n3.Scissors \n4.Quit")
    ch = int(input("Enter your choice"))
    print("user choice == ", ch)

    if ch == 4:
        print("Exiting game. Goodbye!")
        break

    if ch not in (1, 2, 3):
        print("Invalid choice. Please enter 1, 2, 3, or 4.")
        continue

    comp_ch = random.randint(1, 3)
    print("comp choice == ", comp_ch)

    if ch == comp_ch:
        print("It's a tie!")
    elif (ch == 1 and comp_ch == 3) or (ch == 2 and comp_ch == 1) or (ch == 3 and comp_ch == 2):
        print("You win!")
    else:
        print("Computer wins!")