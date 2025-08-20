# create a class
class Person: 
    name = 'Peter'
    
# create an object
p = Person()
print(p.name)

class User:
    fname = 'Mark'
    lname = 'John'
    age = 20
    state = 'Enugu'
    
u = User()
fname = u.fname
lname = u.lname
age = u.age
state = u.state
print(f'Firstname: {fname} \nLastname: {lname} \nAge: {age} \nState: {state}')

class Human:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
h = Human("Elvis", 100)
print(h.name, h.age)

class Student: 
 # attribute
    def __init__(self,name,state):
        self.name = name
        self.state = state
    
# method 
    def greet(self): 
        print(f'hello, my name is {self.name} and i\' m from{self.state} state.')
# create an object(instance) of the class
s = Student('Jude', 'Enugu')
s.greet()        