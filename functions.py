def arithmeticmean(a,b):
    mean=(a+b)/2
    print("The arithmetic mean of",a,"and",b,"is:",mean)


arithmeticmean(2,4)

def average(*number):
    sum=0
    for i in number:
        sum=sum+i

    return sum / len(number)

average(2,2)
