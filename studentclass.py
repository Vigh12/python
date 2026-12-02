class student:
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks
    def display(self):
        print("Name:",self.name)
        print("roll no is:",self.roll_no)
        print("marks:",self.marks)

class studentmanagementsystem:
    def __init__(self):
        self.studentList=[]

    def add_student(self,name,roll_no,marks):
        student1=student(name,roll_no,marks)
        self.studentList.append(student1)
        return True

    def display_students(self):
        # if not self.students:
        #     print("No recors found")
        #     return
        for student1 in self.studentList:
            student1.display()

    def find_student(self,roll_no):
        for student1 in self.studentList:
            if student1.roll_no == roll_no:
                student1.display()
                return student1
        


def main():
    system=studentmanagementsystem()
    system.add_student(1,"so",34)
    system.add_student(2,"sonal",43)
    student1=system.find_student("so")
    #system.display_students()


if __name__ == "__main__":
    main()


