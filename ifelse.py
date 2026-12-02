is_good_credit=False
is_bad_credit=True
payment=1000000

if is_good_credit:
    print("Buyer has a Good Credit")
    down_payment=0.1*payment
    print(down_payment)
elif is_bad_credit: 
    print("Buyer has a Bad Credit")
    down_payment=0.2*payment
    print(down_payment)
    
age=int(input("Enter your Age:"))


if(age>18):
    print("You are Eligible to vote")
else:
    print("not eligible to vote")

