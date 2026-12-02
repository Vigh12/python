# num=int(input("Enter a number:"))

# for i in range(1,11):
#     print(num,"*",i,"=",num*i)


# a=int(input("Enter a number:"))
# b=int(input("Enter a number:"))

# temp=a
# a=b 
# b=temp
# print("After swapping: a =", a, "b =", b)

# a=int(input("Enter a number:"))
# b=int(input("Enter a number:"))
# c=int(input("Enter a number:"))

# if a>b and a>c:
#     print(a,"is the largest number")
# elif b>a and b>c:
#     print(b,"is the largest number")
# elif c>a and c>b:
#     print(c,"is the largest number")

#convert farienheit to celsius

# f=float(input("Enter temperature in farienheit:"))
# c=(f-32)*5/9
# print("Temperature in celsius is:",c)

# text=input("Enter a string:").lower()
# vowels = "aeiou"
# vowelss=[]
# count=0
# for char in text:
#     if char in vowels:
#         count=count+1
    
        
# print("Number of vowels in the string:", count)


# for char in text:
#     if char in vowels:
#         if char not in vowelss:
#             vowelss.append(char)
#             count=count+1

    
# print("The vowels in the string are:", vowelss)
# print("count=",count)


# num=[34,45,90,55,80,12,80,80,80]
# lists=[]
# for i in num:
#     if i%5==0:
#         lists.append(i)
# print(set(lists))


#print leap_year

# year=int(input("Enter the year:"))

# if year % 4 == 0 and year % 100 !=0 or year % 400 == 0:
#     print(year,"is a leap year")

# else:
#     print(year,"is not a leap year")

# for i in range(0,5):
#     for j in range(0,i+1):
#         print(i,end="")
#     print()

# num=int(input("Enter a Number:"))

# rev_num=0

# temp=num
# while num>0:
#     digit=num%10
#     print(digit)
#     rev_num=rev_num*10 + digit 
#     num= num//10

# print("rev_no is",rev_num)

# if rev_num == temp:
#     print("no is pallindrome")
# else:
#     print("no is not pallindrome")
# num=int(input("Enter a Number:"))
# sum=0

# for i in range(1,num):
#     sum=sum+i
# #     print(sum)

# lists=[90,22,333]
# largest=lists[0]
# for i in lists:
#     if i > largest:
#         largest=i
# print(i)

# l=[90,22,333]
# samllest=l[0]
# for j in l:
#     if j < samllest:
#         smallest=j
# print(j)

# num=[11,33,44,55,22,31,13]
# even_count=0
# odd_count=0
# for i in num:
#     if i%2==0:
#         even_count=even_count+1
#     else:
#         odd_count = odd_count + 1

# print(even_count)
# print(odd_count)

# def add(a,b):
#     addition=a+b
#     print("the addition of this numbers are:",addition)

# add(3,4)

# def sub(a,b):
#     subtraction = a-b
#     print("The subtraction of this numbers are:",subtraction)

    
# sub(4,3)

# def mul(a,b):
#     multiplication = a-b
#     print("The multiplication of this numbers are:",multiplication)

# def div(a,b):
#     division= a/b
#     print("The division of this numbers are:",division)


# add(555,555)
# mul(900,67)
# div(90,8)

# f = float(input("Enter the fareinheit:"))
# def ftoc(f):
#     c= (f-32)* 5/9
#     print("celisus:",c)

# ftoc(30)

# def circle(r):
#     areaofcircle= 3.14*r*r
#     print("area of circle is",areaofcircle)

# circle(89)

#simple interest

# p=int(input("principal amt:"))
# t=int(input("years:"))


# def simpleinterest(p,t,r=0.8):
#     simpleinterestamt=(p*r*t)/100
#     print("Simple interest is:",simpleinterestamt)


# simpleinterest(p,t)

dict_countries={
    "India":"NewDelhi",
    "USA":"Washington dc",
    "China":"Bejing",
    "japan": "tokyo",
    "Nepal":" Kathmandu"

}
print(dict_countries)
#printing all keys
print("Keys:",dict_countries.keys())
#printing all values
print("Values:",dict_countries.values())
for key in dict_countries.keys():
    print(key)
for value in dict_countries.values():
    print(value)

def getcapital(dict_countries,country):
    capital = dict_countries.get(country)
    print=("capital=",capital)

getcapital(dict_countries,"India")


student_dictionary = {
    "roll_no":12,
    "name":"Vighnesh",
    "std":12,
    "marks":90,
    "marks":99
}
name = student_dictionary.get("name")
print("Name:",name)
marks= student_dictionary.get("marks")
print("marks:",marks)

def getmarks(student_dictionary,name):
    markss=student_dictionary.get(marks)
    print("marks:",marks)

getmarks(student_dictionary,"Vighnesh")

