class Person:
    def __init__(self, name, idnumber):
        self.name = name 
        self.idnumber = idnumber
    def display(self):
        print(self.name)
        print(self.idnumber)
class Employee(Person):
    def __init__(self, name, idnumber, salary, post):
        self.salary= salary
        self.post = post
        Person.__init__(self, name, idnumber)
a = Employee("Penguin", 2000149819, 50000, "Intern")
a.display()
b= Employee("Anna", 203458321, 40000, "Manager")
b.display()