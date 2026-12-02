# import math

# class Shape:
#     def calc_area():
#         pass
#     def calc_peri():
#         pass

# class circle(Shape):
#     def __init__(self,r):
#         self.r=r
#     def calc_area(self):
#         return math.pi * r*r
#     def calc_peri(self):
#         return 2*math.pi*r

# r=int(input("Enter the radius:"))
# c1=circle(r)
# print("Area of circle is",c1.calc_area())
# print("perimeter of circle is",c1.calc_peri())
class Animal:
    def name():
        pass

    def count_leg():
        pass

class Dog(Animal):
    def __init__(self,n,c):
        self.n=n
        self.c=c
    def name(self):
        return self.n
    def count_leg(self):
        return self.c


dog1=Dog("moti",4)

print("Name of animal:",dog1.name())
print("no of legs:",dog1.count_leg())
        
        