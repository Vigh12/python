x=int(input("Enter a number:"))

match x:
    case 0:
        print("X is zero")
    case _ if x % 2 != 0:
        print("x is a odd number")
    case _ if x % 2 == 0:
        print("the x is a even number")
         
