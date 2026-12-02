class father:
    def father_info(self):
        print("I am his father")

class mother(father):
    def mother_info(self):
        print("I am his mother")
class child(mother):
    def child_info(self):
        print("I am the child")

child1=child()

child1.father_info()
child1.mother_info()
child1.child_info()