# A string is a data type in Python used to store a sequence of characters. A string can be written inside single quotes (' '), double quotes (" "), or triple quotes (''' ''' or """ """). It can contain letters, numbers, symbols, and spaces.

# Single Quote
name = 'Disha'

# Double Quote
city = "Bhubaneswar"

# Triple Quote
message = """Welcome to Python Programming"""

# String containing numbers
age = "25"
#You can write a number inside quotation marks, but it will be treated as a string, not as a number.
# String containing symbols
password = "@Disha123"

print(name)
print(city)
print(message)
print(age)
print(password)
# Important Points:-
# -------------------
# 1. String is a sequence of characters.
# 2. Strings are written inside quotation marks.
# 3. Python supports single, double and triple quotes.
# 4. Strings can contain letters, numbers, symbols and spaces.
# 5. String is an immutable data type in Python (its characters cannot be changed directly after creation).

# Python String Indexing and Slicing:-

# A string supports two important operations: Indexing and Slicing.
# - Indexing: Indexing is used to access one character at a time from a string using its index number.
# - Slicing: Slicing is used to access a group of characters from a string using an index range.
#index:-
# ========
name = "this is my noble computer academy"

print(name[0])  
print(name[1])  
print(name[2])  
print(name[7])  
print(name[8]) 
print(name[10]) 
print(name[11]) 
print(name[13]) 
print(name[12]) 
print(name[-3])
print(name[-13])
print(name[0])
print(name[-1])    

#Slicing:-
# ------------
name = "noble computer academy"
print(name[0:3])  
print(name[1:4]) 
print(name[2:6])  
print(name[2:10:2])
print(name[3:15:3])
#str() Function in Python:-The str() is a built-in function in Python. It is used to convert a value into a string (text) data type.
# n.b:-Note: str() is mainly used for type conversion, not just for creating strings.
# The str() function is a built-in function in Python. It is used to create a string from a value or convert another data type into a string.
# number in to string:-
a = 100
b = str(a)
print(b)
print(type(b))
# Create String Directly Using str():-
name="Noble computer"
print(name)
print(type(name))
# -------------------------
# Strings are immutable objects in Python.:-
# A string is an immutable object in Python, which means its original content cannot be changed after it is created.
# name = "Python"
# name[0] = "J" 

# print(name)# you  can change getting error(str' object does not support item assignment)
# -----------------------
# Python str methods:-
# ------------------------
# The capitalize() method is used to convert the first character of a string into uppercase and all remaining characters into lowercase.
T='noble computer academy'
print(T.capitalize())
p='NOBLE COMPUTER ACADEMY'
print(p.capitalize())




# The title() method is a string method used to convert the first character of each word into uppercase and the remaining characters into lowercase.






# The upper() method is a string method used to convert all characters of a string into uppercase.







# The lower() method is a string method used to convert all characters of a string into lowercase.











# The swapcase() method is a string method used to convert uppercase characters into lowercase and lowercase characters into uppercase.
# swapcase() changes the case of letters in both directions. Digits, spaces and symbols remain unchanged.