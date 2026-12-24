'''# 1. What is a List?
# ---------------------------
# A list is a built-in data type in Python that stores a collection of items (elements) in a
# single variable. Lists are:
# Ordered – items have a defined order.
# Mutable – can be changed after creation.
# Allow duplicates – same value can appear multiple times.
# Heterogeneous – can contain different data types (int, float, string, bool, even another
# list).
# 2. Creating a List
# ----------------------------

# Empty list
empty_list = []
# List with elements
numbers = [10, 20, 30, 40]
mixed = [1, "Hello", 3.14, True]
# Using list() constructor
chars = list("abc") # ['a', 'b', 'c']
# ------------------------------------------------------Indexing and sliceing------------------------------------------

## What is Indexing?
# 1.Indexing retrieves a **single element** from a list using its position.
# 2.Indexing means accessing individual elements of a sequence (like a list, string, tuple,
# etc.) using their position number (index).
# 3.Index starts from 0 for the first element
# 4.Index starts from -1 for the last element (negative indexing)
# ----------------------------
fruits = ["apple", "banana", "mango", "orange", "grape"]
# Positive indexing
print(fruits[0]) # apple (first)
print(fruits[2]) # mango (third)
print(fruits[4]) # grape (last)
# Negative indexing
print(fruits[-1]) # grape (last)
print(fruits[-2]) # orange (second last)
print(fruits[-3]) # mango (third last)

# IndexError - Common Mistake:-
#------------------------------
# fruits = ["apple", "banana", "mango"]
# print(fruits[3]) #  IndexError: list index out of range
# print(fruits[-4]) # IndexError: list index out of range

# Modifying Elements Using Indexing:-
#------------------------------
# Note: Strings and tuples are immutable – you cannot change them using indexing but list are multiple the it will be chnage useing indexing.
numbers = [10, 20, 30, 40, 50]
numbers[2] = 99 # Change third element
print(numbers) # [10, 20, 99, 40, 50]
numbers[-1] = 100 # Change last element
print(numbers) # [10, 20, 99, 40, 100]

# Accessing Elements in Nested Lists:-
#------------------------------

matrix = [
 [1, 2, 3],
 [4, 5, 6],
 [7, 8, 9]
]
# Access row first, then column
print(matrix[0][1]) # 2 (row 0, column 1)
print(matrix[2][2]) # 9 (row 2, column 2)
print(matrix[-1][-1]) # 9 (last row, last column)

# Swap Two Elements:-
#------------------------------
numbers = [1, 2, 3, 4]
numbers[0], numbers[-1] = numbers[-1], numbers[0]
print(numbers) # [4, 2, 3, 1]

# Access Using Variable Index:-
#------------------------------
fruits = ["apple", "banana", "mango", "orange"]
i = 2
print(fruits[i]) # mango
print(fruits[i-1]) # banana

# What are Slices?
#------------------------------
# A slice is a way to extract a portion (sub-section) of a sequence (like a list, string, or tuple) by specifying a start and end index. Slicing creates a new sequence containing the selected elements.
# Key point: Slicing does not modify the original sequence; it returns a new copy of the extracted part.

# Slice Syntax:-
#--------------------------
# sequence[start:stop:step]
#-----------------------------
# Parameter Description:-
# ++++++++++++++++++++++++++++
# start:- Index where slice begins (included). Default = 0 stop
# Index :- where slice ends (excluded). Default = length of sequence
# step :-Increment between indices. Default = 1
# Remember: The stop index is exclusive – the element at stop is not included.

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# Extract elements from index 2 to 5 (5 excluded)
print(numbers[2:5]) # [2, 3, 4]
# From start to index 4 (4 excluded)
print(numbers[:4]) # [0, 1, 2, 3]
# From index 5 to end
print(numbers[5:]) # [5, 6, 7, 8, 9]
# Entire list (copy)
print(numbers[:]) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# The Step Parameter (Jump/Interval):-
#-----------------------------
# The step value determines how many indices to skip.
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# Every 2nd element
print(numbers[::2]) # [0, 2, 4, 6, 8]
# Every 3rd element from index 1 to 8
print(numbers[1:8:3]) # [1, 4, 7]
# All elements, step 1 (default)
print(numbers[::1]) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Negative Indices in Slices:-
#-----------------------------

# Negative indices count from the end.
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# Last 3 elements
print(numbers[-3:]) # [7, 8, 9]
# Elements from index -6 to -2 (-2 excluded)
print(numbers[-6:-2]) # [4, 5, 6, 7]
# From start to second-last
print(numbers[:-1]) # [0, 1, 2, 3, 4, 5, 6, 7, 8]

# Negative Step (Reverse Slicing):-
#-----------------------------
# A negative step makes the slice go backward.
 
numbers = [0, 1, 2, 3, 4, 5]
# Reverse the entire list
print(numbers[::-1]) # [5, 4, 3, 2, 1, 0]
# From index 4 down to 1 (not including 1)
print(numbers[4:1:-1]) # [4, 3, 2]
# From index 5 to 0, step -2
print(numbers[5:0:-2]) # [5, 3, 1]

# Important with negative step:
# start should be greater than stop (since we are going backward)
# The stop index is still exclusive

# Slice with Variables
# You can use variables as start, stop, and step.
numbers = [10, 20, 30, 40, 50, 60, 70]
start = 1
stop = 5
step = 2
print(numbers[start:stop:step]) # [20, 40]


# Modifying Lists Using Slices:-
# ----------------------------
# Since lists are mutable, you can replace a slice with new elements.
numbers = [1, 2, 3, 4, 5]
# Replace elements from index 1 to 3 with [99, 88]
numbers[1:4] = [99, 88]
print(numbers) # [1, 99, 88, 5]
# Insert elements without removing
numbers[2:2] = [77, 66]
print(numbers) # [1, 99, 77, 66, 88, 5]
# Delete a slice
numbers[1:4] = []
print(numbers) # [1, 66, 88, 5]
# ------------------------------------------------------Traversing------------------------------------------
# What is Traversing?
# Traversing means visiting each element of a list one by one to access or process them.
# 6 Ways to Traverse a List:-
# --------------------------------
# 1. Simple for loop (Most Common):-
fruits = ["apple", "banana", "mango", "orange"]
for fruit in fruits:
 print(fruit)

#  2. Using Index (for loop with range):-
fruits = ["apple", "banana", "mango", "orange"]
for i in range(len(fruits)):
 print(f"Index {i}: {fruits[i]}")

# 3. Using enumerate() (Best when you need both index and value):-
fruits = ["apple", "banana", "mango", "orange"]
for index, fruit in enumerate(fruits):
    print(f"{index} →{fruit}")

#  With custom start index:-
for index, fruit in enumerate(fruits, start=1):
    print(f"{index} → {fruit}")

# 4. Using while loop
food=["apple", "banana", "mango", "orange"]
i=0
while i<len(food):
    print(food[i])
    i+=1

# 5. Reverse Traversal (Backward)
fruits = ["apple", "banana", "mango", "orange"]
# Method 1: Using reversed()
for fruit in reversed(fruits):
 print( "All reverse fruits:-",fruit)
 
 # Method 2: Using negative indexing
for i in range(len(fruits)-1, -1, -1):
 print(fruits[i])
 
 
 # Method 3: Using slicing
for fruit in fruits[::-1]:
 print(fruit)
 # ------------------------------------------------------list Method------------------------------------------
#  ------------------------------------------
# 1. append() – Add an element at the end:-
# --------------------------------------------
# Adds a single element to the end of the list.
# Syntax: list_name.append(element)
# Rule: Only one element at a time.
# सूची के अंत में एक तत्व (element) जो ड़ता है।
# नि यम: एक बा र में केवल एक ही तत्व जो ड़ सकते हैं।

A = [10, 20, 30, 40, 50, 60]
A.append(100)
print(A) # Output: [10, 20, 30, 40, 50, 60, 100]
A.append(101)
print(A) # Output: [10, 20, 30, 40, 50, 60, 100, 101]

# 2. extend() – Add multiple elements:-
# -----------------------------------------------
# Adds all elements from an iterable (list, tuple, etc.) to the end of the list.
# Syntax: list_name.extend(iterable)

# किसी iterable (जैसे list, tuple) के सभी तत्वों को सूची के अंत में जो ड़ता है।
# Syntax: list_name.extend(iterable)

B = [1, 2, 3, 4, 5, 6, 7]
C = [10, 30, 40, 80, 100]
B.extend(C)
print(B) # Output: [1, 2, 3, 4, 5, 6, 7, 10, 30, 40, 80, 100]
B.extend(['ram', 'hari'])
print(B) # Output: [1, 2, 3, 4, 5, 6, 7, 10, 30, 40, 80, 100, 'ram', 'hari']

# 3. len():- Get number of elements
# ------------------------------------
# Returns the total number of items in the list. Counting starts from 1.
# Syntax: len(list_name)
S = [1, 2, 3, 4, 5, 6]
print(len(S)) # Output: 6


# 4. insert() – Add element at a specific position
# -----------------------------------------------------
# Inserts an element at a given index. Existing elements shift to the right.
# Syntax: list_name.insert(index, element)

Name = ["rama", "hari", "sita", "raju"]
print(Name) # Output: ['rama', 'hari', 'sita', 'raju']
Name.insert(0, "rani")
print(Name) # Output: ['rani', 'rama', 'hari', 'sita', 'raju']


# 5. count():-Count occurrences of a value
# ---------------------------------------------------
# Returns the number of times a specific value appears in the list.
# Syntax: list_name.count(value)
number = [10, 20, 30, 60, 20, 50, 40, 20]
n = number.count(20)
print(n) # Output: 3
 
#  6. min() and max() – Smallest and largest values
#  ----------------------------------------------
# min() returns the smallest element, max() returns the largest element in the list.
# Syntax: min(list_name) , max(list_name)
# min() सबसे छो टा तत्व लौ टा ता है, max() सबसे बड़ा तत्व लौ टा ता है।
number = [10, 20, 30, 60, 20, 50, 40, 20]
print(max(number)) # Output: 60
print(min(number)) # Output: 10

# 7. reverse() – Reverse the order of elements
# # -------------------------------------------
# Reverses the elements of the list in place (original list changes).
# Syntax: list_name.reverse()
# सूची के तत्वों के क्रम को उलट देता है (मूल सूची बदल जा ती है)।
Student = ["ram", "mama", "Priya", "Aman"]
print(Student) # Output: ['ram', 'mama', 'Priya', 'Aman']
Student.reverse()
print(Student)

# 8. sort() – Sort the list
# ------------------------------------
# Sorts the list in ascending order (by default) in place. You can use reverse=True for
# descending order.
# Syntax: list_name.sort() or list_name.sort(reverse=True)
# सूची को आरो ही (ascending) क्रम में क्रमबद्ध करता है। मूल सूची बदल जा ती है।

number = [10, 100, 1, 20, 30, 60, 20, 50, 40, 20]
number.sort()
print(number) # Output: [1, 10, 20, 20, 20, 30, 40, 50, 60, 100]
Student = ["ram", "raju", "mama", "Priya", "Aman"]
Student.sort()
print(Student) # Output: ['Aman', 'Priya', 'mama', 'raju', 'ram'] (capital letters come first)

# 9.pop() – Remove and return an element by index
# ----------------------------------------------
# Removes the element at the given index and returns it. If no index is given, removes and
# returns the last element.
# Syntax: list_name.pop(index) or list_name.pop()
Student = ["ram", "raju", "mama", "Priya", "Aman"]
Student.pop() # removes 'Aman'
Student.pop(1) # removes 'raju'
print(Student) # Output: ['ram', 'mama', 'Priya']

# 10. clear() – Remove all elements
# -----------------------------------------
# Removes all items from the list, making it empty.
# Syntax: list_name.clear()
# सूची के सभी तत्व हटा देता है, सूची खा ली हो जा ती है।

Number = [10, 20, 50, 70, 80, 100]
Number.clear()
print(Number) # Output: []


# 11. del statement – Delete a slice or the whole list
# ----------------------------------------------------
# del is not a method but a Python statement. It can delete a range of elements or the entire list.
# Syntax: del list_name[start:end] or del list_name
Color = ["red", "black", "green", "orange", "pink"]
del Color[1:3] # removes index 1 and 2 (black, green)
print(Color) # Output: ['red', 'orange', 'pink']


# 12. remove() – Remove the first occurrence of a value
# -------------------------------------------------------
# Removes the first occurrence of a specified value from the list. Raises an error if value not found.
# Syntax: list_name.remove(value)
# दी गई value की पहली घटना (occurrence) को सूची से हटा ता है। यदि value नहीं मि ली तो error आता है।

Student = ["ram", "raju", "mama", "Priya", "Aman", "ram", "sita"]
Student.remove("ram") # removes the first 'ram'
print(Student) # Output: ['raju', 'mama', 'Priya', 'Aman', 'ram', 'sita']'''
# len():-
a=[20,30,50,60,'puja',8.6,222]
print(len(a))
# 5. count():-Count occurrences of a value
# ---------------------------------------------------
# Returns the number of times a specific value appears in the list.
# Syntax: list_name.count(value)
number = [10, 20, 30, 60, 20, 50, 40, 20]
n = number.count(20)
print(n) 
# ------------------------------------------------------the End------------------------------------------


