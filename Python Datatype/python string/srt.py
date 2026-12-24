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
name = "hello python programming"
result = name.title()
print(result)
# The upper() method is a string method used to convert all characters of a string into uppercase.
name = "hello python"
print(name.upper())
# The lower() method is a string method used to convert all characters of a string into lowercase.
name = "HELLO PYTHON"
print(name.lower())
# The swapcase() method is a string method used to convert uppercase characters into lowercase and lowercase characters into uppercase.
# swapcase() changes the case of letters in both directions. Digits, spaces and symbols remain unchanged.
name = "Hello PYTHON"
result = name.swapcase()
print(result)
result_2=result.swapcase()
print(result_2)
# Count() is a string method used to count how many times a specific character or substring appears in a string.
text = "banana"
print(text.count("a"))
print(text.count("a"))      
print(text.count("na"))     
print(text.count("a", 2))   
# 1. Count a single character or substring:
#    The count() method can count how many times a single character or a group of characters (substring) appears in a string.
# 2. Case-sensitive:
# #    The count() method treats uppercase and lowercase letters as different characters.
d="Banana".count("A")  
print(d)
text = "python programming"
print(text.count("pro"))
text = "python python PYTHON"
print(text.count("python"))
#startswith() Method:-The startswith() method is used to check whether a string starts with a specific character or substring.
text = "Python Programming"
print(text.startswith("Python"))
print(text.startswith("Pro"))
#endswith() Method:-The endswith() method is used to check whether a string ends with a specific character or substring.
text = "noble computer academy"
print(text.endswith("academy"))
print(text.endswith("noble"))
#index() Method :-is a string method used to find the position (index number) of a specific character or substring in a string.
# Returns the index position if found.	
# Returns an error if not found.
text = "Python Programming"
print(text.index("P"))
print(text.index("o"))
text = "Python Programming"
print(text.index("Programming"))
#Important Points
# -------------------
# 1. Indexing starts from 0.
# 2. It returns the position of the first occurrence.
# 3. It is case-sensitive.
# 4. If the specified character or substring is not found, it raises a ValueError.
# find() Method:-is a string method used to find the position (index number) of a specific character or substring in a string.
# It returns the index number of the first occurrence of the specified character or substring.
# Important Points:-
# ---------------------
# 1. It returns the index position of the first occurrence.
# 2. Indexing starts from 0.
# 3. It is case-sensitive.
# 4. If the specified character or substring is not found, it returns -1.
# 5. It does not generate an error when the character is not found.
text = "Python Programming"
print(text.find("P"))
print(text.find("o"))
print(text.find("Programming"))
print(text.find("z"))
# split() Method:- The split() method is a string method used to divide a string into a list of smaller strings (words) based on a specified separator.
# Important Points
# ===================
# 1. split() divides a string into smaller parts.It is a string method used to split a string into a list.
# 2. It returns a list.
# 3. By default, it splits the string using whitespace (spaces, tabs, or newlines).
# 4. We can specify a separator such as comma , or hyphen -.
text = "I learn Python programming Daliy"
result = text.split()
print(result)
#replace() Method:-is a string method used to replace a specific character or substring with another character or substring in a string.
text = "Banana"
result = text.replace("a", "o")
print(result)
text = "I love Java"
result = text.replace("Java", "Python")
print(result)