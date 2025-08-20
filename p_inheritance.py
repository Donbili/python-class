# create a Parent class
class Person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
    def myName(self):
        print(self.fname, self.lname)
        
# creat a child class
class User(Person):
    pass

# create an object
p = Person('Jane', 'Mark')
p.myName()

# parent class
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def st_name(self):
        print(self.name, self.age)
        
# child class
class St(Student):
    def __init__(self, name, age):
        super().__init__(name, age)
        
# object for child
s = St('Jude', 20)
print(f'Namea: {s.name}\nAge:{s.age}')

# object for parent
s1 = Student('David', 15)
s1.st_name
    
    # add as properties
class Worker:
    def __init__(self, name, state):
        self.name = name
        self.state = state
        
class Wk(Worker):
    def __init__(self, name, state):
        super().__init__(name, state)
        self.salary = 500
        
w = Wk('Jay', 'Enugu')
print(f'Name: {w.name} State: {w.state} Salary: {w.salary}')


class Car:
    def __init__(self, name, model):
        self.name = name
        self.model = model
    def carName(self):
        print(self.name, self.model)
        
class Mycar(Car):
    def __init__(self, name, model, year):
        super().__init__(name, model)
        self.year = year
    
    def aboutCar(self):
        print(self.name, self.model, self.year)
        
c =Mycar('Toyota', 'xle670', 2024)
c.aboutCar()