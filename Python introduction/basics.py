 # what is python ?
# Python is a high-level, interpreted programming language known for its simplicity and readability. It was created by Guido van Rossum and first released in 1991.

# Key Features:-
# ----------------
# Easy to learn and use – Clean syntax that resembles plain English

# Interpreted – Code runs line by line, making debugging easier

# Dynamically typed – No need to declare variable types explicitly

# Object-oriented – Supports classes, inheritance, and polymorphism

# Extensive standard library – "Batteries included" philosophy

# Cross-platform – Works on Windows, macOS, Linux, and more
# ===========================================================================================
# what is  tokens:-
#  A token is the smallest unit (smallest part) of a program that has meaning to the compiler/interpreter.
# tokens are 5 types:-
# ==========================
# 1.keyword
# 2.identifiers
# 3.literals
# 4.Operators
# 5.punctuators
# ex:-
# ----------
# x=10+5
# x===>identifier
# =--->operator
# 10=====>literal
# +-------->operator
# 5------>literal
# ================================
# 1.keyword
# ---------------------
# keywords are reserved words with special meaning.
import keyword
print(keyword.kwlist)
print(len(keyword.kwlist))
# -------------------------
#  Identifier:-
# -------------------------
# An identifier is the name given to a variable, function, class, or any object.

#  Examples of Identifiers
name = "Disha"
age = 20
total_marks = 95
#  `name`, `age`, `total_marks`, `myFunction` = identifiers
# Invalid Identifiers
'''
1name = "abc"     #  cannot start with number
my-name = "abc"   #  hyphen not allowed
class = 10        #  keyword used
'''
# Rules for Identifier:-
# -----------------------
# 1. Must start with **letter (a-z, A-Z) or underscore (_)**
# 2. Cannot start with a number
# 3. No special symbols (@, #, -, etc.)
# 4. Cannot use **keywords** (like `if`, `for`, `class`)
# 5. Case-sensitive (`Name` ≠ `name`)
# ---------------------------------------------------------
# literals:-
# -----------------------------------------
# literals are fixed value assigned to variable
# integer
# -------------
x=10
# float:-
# -------
y=4.5
# string
g="python"
#boolean 
is_valid=True
# -------------------------------
# operator:-
# operators are symbols used to perform operations.
# +,-,*,/,//,and,or ,not,<,>,etc...
# ----------------------------------------------------
# punctuators:-
# -----------------------------
# symbols used to separate parts of code
# (),{},[],.,-=#@$%
# ======================================================
# Variable
# A variable is a container used to store data values.
# Examples of Variables
x = 10
name = "Python"
price = 99.99
print(x)
print(name)
print(price)
# -----------------------------
# multiple variable assig one values:-using(=)
# --------------------------------------
a=b=c=10
print("A values:",a)
print("B values:",b)
print("C values:",c)
# ==========================================
# assig multiple  value into multiple variable:-
# ===========================================
x,y,z=60,"disha",2.4
print("X values:",x)
print("Y values:",y)
print("Z values:",z)
# type():-
# it tells you which types of data a variable holds
name="disha"
age=24
number=3.7
c=3+2j
print("Name values:-",name)
print("NAMe values type:-",type(name))
print("Age values:-",age)
print("Age values type:-",type(age))
print("Nmuber values:-",number)
print("number values type:-",type(number))
print("c value:-",c)
print("c valuetype:-",type(c))

# Variables in Python
first_name = 'disha'
last_name = 'panigrahi'
country = 'india'
city = 'odisha'
age = 22
is_married = False
skills = ['HTML', 'CSS', 'JS', 'React', 'Python']
person_info = {
   'firstname':'disha',
   'lastname':'panigrahi',
   'country':'india',
   'city':'odisha'
   }
# Printing the values stored in the variables

print('First name:', first_name)
print('First name length:', len(first_name))
print('Last name: ', last_name)
print('Last name length: ', len(last_name))
print('Country: ', country)
print('City: ', city)
print('Age: ', age)
print('Married: ', is_married)
print('Skills: ', skills)
print('Person information: ', person_info)

#Multiple variables can also be declared in one line:
#  you can assign several variables to the multiple value in one line.
first_name, last_name, country, age, is_married = 'disha', 'panigrahi', 'india', 22, False

print(first_name, last_name, country, age, is_married)
print('First name:', first_name)
print('Last name: ', last_name)
print('Country: ', country)
print('Age: ', age)
print('Married: ', is_married)

# Multiple Variables Referencing the Same Value:-
#  you can assign several variables to the same value in one line.
a = b = c = 10
print(a, b, c) # 10 10 10
b = 20 # only b changes
print(a, b, c) # 10 20 10

#  What is type() ?
# ---------------------------------------------
# type() is a built-in function used to get the data type of an object.
# It can also be used to create new classes dynamically (advanced usage).
# Syntax:-
# type(object)
print(type(42)) # <class 'int'>
print(type(3.14)) # <class 'float'>
print(type("Hello")) # <class 'str'>
print(type([1, 2, 3])) # <class 'list'>

# Different python data types:-

first_name = 'disha'     # str
last_name = 'panigrahi'       # str
country = 'india'         # str
city= 'india'            # str
age = 22                  # int, 

# Printing out types
print(type('disha'))     # str
print(type(first_name))     # str
print(type(10))             # int
print(type(3.14))           # float
print(type(2+3j))         # complex
print(type(True))           # bool
print(type([1, 2, 3, 4]))     # list
print(type({'name':'disha','age':22, 'is_married':False}))    # dict
print(type((1,2)))    # tuple
print(type(zip([1,2],[3,4])))   # set



print(type(10))                  # Int
print(type(3.14))                # Float
print(type(1 + 3j))              # Complex
print(type('disha'))          # String
print(type([1, 2, 3]))           # List
print(type({'name':'disha'})) # Dictionary
print(type({9.8, 3.14, 2.7}))    # Set
print(type((9.8, 3.14, 2.7)))    # Tuple

# -------------------------------------------------
#  What is Type Casting?
# =====================================================
# Type casting means converting one data type into another.
#  Example:

x = "10"
y = int(x)   # string → integer
print(y)     # 10
print(type(y))
#  1. Convert string to integer

x = "25"
y = int(x)
print(y + 5)

#  2. Convert integer to float
x = 10
y = float(x)
print(y)
# 3. Convert float to integer

x = 5.9
y = int(x)
print(y)
# 4. Convert integer to string
x = 100
y = str(x)
print(y + " Python")

# 7. Boolean type casting
print(bool(0))
print(bool(1))
print(bool(""))
print(bool("Hello"))

# 8. Convert list to tuple:-
x = [1, 2, 3]
y = tuple(x)
print(y)
# ------------------------------------------------------------------------ass----------------------------------------------------
#  int to float
num_int = 10
print('num_int',num_int)         # 10
num_float = float(num_int)
print('num_float:', num_float)   # 10.0

# float to int
gravity = 9.81
print(int(gravity))             # 9

# int to str
num_int = 10
print(num_int)                  # 10
num_str = str(num_int)
print(num_str)                  # '10'

# str to int or float
num_str = '10'
n= int(num_str)
print(n) # 10
u= float(num_str)
print(u)

# str to list
first_name = 'disha'
print(first_name)               # 'disha'
first_name_to_list = list(first_name)
print(first_name_to_list)       


  
  
  
# ===================================================================
# Input Function in Python :-
# The input() function is used to take input from the user while the program is running.Whatever the user types is returned as a string (text).
# input() function is used to **take input from the user (keyboard)
name = input("Enter your name: ")
print("Hello", name)
# Note: input() always gives you a string, even if the user types a number.
# Converting Input to Other Types:-
# Since input() returns a string, you often need to convert it to other types like integer,float, etc. Here are the conversion functions:-
# ---------------------------------------------
# 1. int() – Convert to Integer (Whole Number):-
# ----------------------------------------------
# Use int() when you need a whole number (e.g., age, quantity).
age = int(input("Enter your age: ")) # "25" → 25
next_year = age + 1
print("Next year you'll be", next_year)
# NOTES:-If user types 25.5 or abc , you'll get an error. Only whole numbers allowed.
# -----------------------------------------------
# 2. float() – Convert to Float (Decimal Number):-
# -----------------------------------------------
# Use float() when you need decimal numbers (e.g., price, weight, percentage).
price = float(input("Enter product price: ")) # "19.99" → 19.99
total = price * 1.05 # add 5% tax
print("Total with tax:", total)
# Notes:-Works with both 10 (becomes 10.0 ) and 10.5 .
# 3. str() – Convert to String (Text):-
# You rarely need str() for input because input() already returns a string. But it’s useful when you want to combine numbers with text or convert other types to string.
age = 25
message = "I am " + str(age) + " years old"
print(message)

# 4. eval() – Evaluate Expression:-
# eval() is a built-in Python function that evaluates a string as a Python expression and returns the result.
result = eval("10 + 5")
print(result)
results = eval(input("Enter a math expression: "))
print(results)
# Advantages:-
# Evaluates expressions dynamically.
# Useful for calculators and formula evaluation.
# Disadvantages:-
# Security risk if used with untrusted user input.
# Can execute harmful code.
#  फायदे
# Dynamic expressions को evaluate कर सकता है।
# Calculator और formula processing में उपयोगी।
# नुकसान
# Untrusted input पर इस्तेमाल करना खतरनाक है।
# Malicious code execute हो सकता है।
# eval() is a built-in Python function that evaluates a string as a Python expression and returns its result.
# eval() Python का built-in function है जो string को Python expression के रूप में evaluate करके उसका परिणाम (result) लौटाता है।

#program to display sum of two numbers using print command:-
# --------------------------------------------------------
x=10
y=3
print('sum of', x , 'and' ,y, 'is',x+y )
#program to display multple of two numbets using print command:-
# ---------------------------------------------------------------
n1=5
n2=3
print('product of',n1,'and',n2, 'is',n1*n2)
# program to demonstrate how to enter data using input command:-
# -------------------------------------------------------------
print('what is your name?')
f=input()
print('what is your age:-')
d=input()
print('wellcome to noble '+ f +' your age is '+ d )
#program to demonstrat input command with message:-
# -----------------------------------------------
name=input('enter your Name:- ')
print('you are ' ,name)
#program to accept student's details using the input function:-
# -------------------------------------------------------------------
name=input('enter your name:-')
marks= input('enter your marks:-')
address=input('enter your address:-')
print('name:-',name,'marks:-', marks,'address:-' ,address)

#program to check input type in python:-
# -----------------------------------------
number=input('enter a number:-')
name=input('enter a name:-')
print('type of number:-',type(number))
print('type of name:- ' , type(name))
