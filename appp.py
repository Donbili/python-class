import mod
from mod import greet, myFunction,Person
from mod import *
# importing from another folder
from demo.main import * 
from demo.main import Human
# importing the whole file
from demo import main

mod.greet('Peter')
print(mod.myFunction("John"))
greet("David")
p = Person()
print(p.fname)
print(User)

h = Human()
print(h.username)