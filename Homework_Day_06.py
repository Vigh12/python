#1. Create a class named as Dog 
#Send its name and breed as parameters to object and print . 
#Create 5 objects of dog class and print values .

# class Dog:
#     def __init__(self, name, breed):
#         self.name = name
#         self.breed = breed

#     def getName(self):
#         return self.name

#     def getBreed(self):
#         return self.breed

#     def display(self):
#         d_name = self.getName()
#         print(f"Name of dog = {d_name}")
#         d_breed = self.getBreed()
#         print(f"Breed of dog = {d_breed}")


# d1 = Dog("Bruno", "Labrador")
# d2 = Dog("Sheru", "German Shepherd")
# d3 = Dog("Tommy", "Beagle")
# d4 = Dog("Moti", "Pug")
# d5 = Dog("Rocky", "Golden Retriever")

# d1.display()
# d2.display()
# d3.display()
# d4.display()
# d5.display()

# #2. Create a class Car . Initialize its attributes - name, brand, color, year 
# # Print all details and if year is less than 2000 print “ {car name } should go in scrap .
# class Car:
#     def __init__(self, name, brand, color, year):
#         self.name = name
#         self.brand = brand
#         self.color = color
#         self.year = year

#     def getName(self):
#         return self.name

#     def getBrand(self):
#         return self.brand

#     def getColor(self):
#         return self.color

#     def getYear(self):
#         return self.year

#     def display(self):
#         c_name = self.getName()
#         print(f"Name of car = {c_name}")
#         c_brand = self.getBrand()
#         print(f"Brand of car = {c_brand}")
#         c_color = self.getColor()
#         print(f"Color of car = {c_color}")
#         c_year = self.getYear()
#         print(f"Year of car = {c_year}")
#         if c_year < 2000:
#             print(f"{c_name} should go in scrap.")


# c1 = Car("Swift", "Maruti Suzuki", "Red", 2018)
# c2 = Car("Ambassador", "Hindustan Motors", "White", 1995)
# c3 = Car("City", "Honda", "Silver", 2010)
# c4 = Car("Maruti 800", "Maruti Suzuki", "Blue", 1990)
# c5 = Car("Nexon", "Tata", "Black", 2022)

# c1.display()
# c2.display()
# c3.display()
# c4.display()
# c5.display()


class calculator:
    def __init__(self):
        pass

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Error: Division by zero is not allowed."
        return a / b

c1 = calculator()
print("Addition:", c1.add(10, 5))
print("Subtraction:", c1.subtract(10, 5))  
print("Multiplication:", c1.multiply(10, 5))
print("Division:", c1.divide(10, 5))