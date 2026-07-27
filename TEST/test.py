# Python MockTest -1 - Intro Python, DataTypes, Variables, Type Conversion, Operators,
# 1️⃣What is Python?
# A)Python is an high level programming language , hybrid  which is mixture of Interpreted and compiled also it is general purpose programming language known for its simple syntax.It is used to creates applications 
 # it was  Created By Guido van Rossum
#Features of py
#1)Easy to understand
#2)platform independent
#3)Case sensitive
#4)free and open source

# 2️⃣What is a Variable?
#A)Vaiable is name used to store the data in memory
# ex: x=10(here x is an variable)
#      print(x)





# 3️⃣What is Indentation in Python?
#Indentation in pytjon referd to spaces at the begginging of Line it uses Indentation in block of lines instead of {}
# 4️⃣What are Sequential Data Types? Explain each with two examples and outputs.
#A)Sequential Data Types can store mulitple values 
#they are 3 types Sequential Data Types in python
#1)List
# it is mutable and written in [] braces
#ex: list=[1,2,3]
#print(list)
#2)Tuple
# it is im mutable and written in () braces
#ex: tup=(1,2,3)
#print(tup)
#3)String
#collection of chracters
#ex: str="haha"
#print(str)
# 5️⃣What is an Operator? Why do we use it?
#An Operator is an symbol which perform operations on operator
# Why do we use it?
# to perform operations
#compare values
#assign values
# 6️⃣Explain Arithmetic Operators in Python with examples.
# A) Arithmetic Operators in Python are used to perfrom  Mathemathical Operations like Additions,Subtraction,Multiplication,Division,Modulo, Floor Division and exponentials.
#  + Addition :it adds the value
# - Subtraction:it removes the value
# x Multiplication:Multipiles the value
# % Modulo: returns remainder
# / Division: divides the value and returns quotient
# //Floor Division:returns itnger quotient
# **Exponential:Raise power

# 7️⃣Is Python an interpreter-based or compiler-based language? Explain.
# A)Python is an hybrid level language whivh is mixture of both compiler and interpreter where it compiles the whole program and then interpreted therefore it combines both the features.
# 8️⃣How do you check memory allocation of a variable? How do you check Python keywords?
# to check Memory Allocation of a variable we use id(). id() returns the memory address of the variable.
# 9️⃣What is the difference between is and == in Python?
# A)is:
#  it checks the value and compares it
# checks the equality
#  ==:
# check memory location
# checks identity
# a = [2,3]
# b = [2,3]

# print(a == b)//true
# print(a is b)//false


#  🔟 What is Dynamic Typing?
# Dynamic typing refer to the type of variables are decided at the run time
# ex:a=10
#    a="hello"
# print(a)//hello
#  1️⃣1️ What is Implicit and Explicit Type Conversion?
# Implicit Convertion : Implicit Convertion is done Automtically done by thepython it-self
# ex:a = 3
    # b= 1.5   
#       print(a+b)//4.5
# Explicit Convertion:Explicit Convertion is done Manually
# x = 2
# y=int(x)
# print(y)//2
# 1️⃣2️ What are Mutable and Immutable Data Types?
# Mutable:Which values can be  changed after creation without changing their memory address.
# it uses [] braces
# ex:
# 1)list
# 2)Set
# Immutable:Which values can't be  changed after creation without changing their memory address.
# ex:
# 1)float
# 2)int
# 3)bool
# 4)string
# 5)tuple
# 1️⃣3️ Explain the difference between Mutable and Immutable types with examples.
#  Mutable:
# ex:
# list:[1,2,3]
# list[0]=0
# print(list)//0,1,2,3
# 
# Immutable:
# ex:
# tup(1,2,3)
# tup(0)=0//it gives error because tuple is immutable

# 1️⃣4️ How do you convert a set into a list and a tuple in Python?
# s = {,2,3}
# lst = list(s)
# tup = tuple(s)

# print(lst)
# print(tup)

# 1️⃣5️ What is the difference between a list and a tuple in Python
# list              tuple
# Mutable           Imutable
# uses[ ]           Mutable()
# slow             faster