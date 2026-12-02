
student_dictionary = {
    "roll_no":12,
    "name":"Vighnesh",
    "std":12,
    "marks":90,
    "marks":99
}
print(student_dictionary)

roll_no = student_dictionary["roll_no"]
print("Roll No:",roll_no)

name = student_dictionary.get("name")
print("Name:",name)


student_dictionary["marks"] = 100.9
print(student_dictionary)

#printing all keys
print("Keys:",student_dictionary.keys())
#printing all values
print("Values:",student_dictionary.values())

for key in student_dictionary.keys():
    print(key)

student_dictionary["emp_joindt"] = 2025
print(student_dictionary)

