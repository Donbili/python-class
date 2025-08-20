# Fuunction
def greet():
    print('Hello, Elvis')

greet()

# parameter
def myFun(name):
    print(f"greetings {name}")


myFun('James')  # arguments


def myFunction(name, age):
    print(f"{name} is {age} years old")


myFunction('James', 12)

# example


def add_number(a, b):
    return a + b


result = add_number(5, 10)
print(result)

# Arbitrary Arguments (*args)
def family(*kids):
    print(kids[0])

family("Jane", 'Mark', 'Jude', 'Mercy')

# Printing all arguments
def print_all(*args):
    for arg in args:
        print(arg)

print_all('apple', 'Pineapple', 'cherry')

# Keyword Arguments
def MyFamily(child1, child4, child2, child3):
    print('The youngest child is ' + child4)

MyFamily(child1='David', child2='Hope', child3='Joy', child4='Peter')

# Arbitrary Keywords Arguments (**kwargs)

def person(**kwargs):
    print(kwargs['fname'])

person(fname='Jay', lname= "John", state = 'Lagos', age = 19)

# Using **kwargs to greet people by name and age
def greet_people(**people):
    for name, age in people.items():
        print(f"Hello, {name}! you are {age} years old.")

greet_people(Charlie=20, David=16, Joy=10)        

# Combining *args and **kwargs
def introduce_person(age, *args, **kwargs):
    print(f'Age: {age}')
    print("hobbies:", ", ".join(args))
    for name, job in kwargs.items():
        print(f"{name} works as a {job}")

introduce_person(25, 'reading', 'gaming', 'Cooking', Elvis="Engineer", Rhoda="Artist")        