# set:- set is collect of element .inclosed in {}.
# it stores unordered,unindexed,and unique element.
# set is mutable( can be change) but elements inside it must be immutable.
# it is automatically removes duplicates.
# ---------------------------------------------------create set----------------------------------------------
A={1,2,3,4,5,6}
print('set of number :-', A)
print("typeof A:-",type(A))
B={"mama","puja","sona","raju","rabi"}
print('set of srting:-', B)
print("typeof A:-",type(B))
# ------------------------------------------------------create empty set------------------------------------------
p=set()
print('empty set :-', p)
print("typeof A:-",type(p))
#------------------------------------------------------------create set using set function------------------------------
text="noble computer academy"
char_set=set(text)
print("unique characters:-",char_set)

# --------------------------------------------------------------create aset from a list-----------------------------------
list=[10,20,30,40,50]
my_set=set(list)
print(my_set)
#---------------------------------------------------------------------set iterable-----------------------------------------
o={20,30,40,50,60,80}
for i in o:
    print(i)
# ----------------------------------------------------------check set--------------------------------------------------------
my_set={"raju","rani","sona"}
print('rani' in my_set)
print('smita' in my_set)
print("smita" not in my_set)
# --------------------------------------------------------------------set function------------------------------------------
#union():- method return a new set cotaining all unique elements from both sets(no duplicates).
# syntax: st.union(set2,set3,....)
# it i only remove duplicates value.
v={1,2,3,4,5}
b={6,7,8,3,4}
print(v.union(b))
print("use symbol:-", v|b)
# ---------------------------------------------------------question_1-----------------------------------------
# 1-english_student:-stuents enrolled in english class.
# 2-history_student:-stuents enrolled in history class.
# you need to:-
# creat a new set called all_studnet using the union() method.
# print the total number of unique students.
# print the all_students set.
english_student={"raju","puja","sona","rani"}
history_student={"sona","simran","ravi","raju"}
All_student=english_student.union(history_student)
print("Total unique student :-", len(All_student))
print("All stuents :",All_student)
# intersection():- method returns anew set containing only the element that are common to both set.
# syntax: set.intersection(set2,set3,....).
# finds only common element
v={1,2,3,4,5}
b={6,7,8,3,4}
print(v.intersection(b))
print("use symbol:-", v&b)
# ---------------------------------------------------------question_2-----------------------------------------
# 1-english_student:-stuents enrolled in english class.
# 2-history_student:-stuents enrolled in history class.
# you need to:-
# find students enrolled in both courses using intersection()
# print the number of student in both
english_student={"raju","puja","sona","rani"}
history_student={"sona","simran","ravi","raju"}
All_student=english_student&history_student
print("Total unique student :-", len(All_student))
print("All stuents :",All_student)
# difference():- method returns anew set with elements only present in the first set,but not in the other(s)
v={1,2,3,4,5}
b={6,7,8,3,4}
print(v.difference(b))
print("use symbol:-", v-b)
# ---------------------------------------------------------question_3-----------------------------------------
# 1-english_student:-stuents enrolled in english class.
# 2-history_student:-stuents enrolled in history class.
# you need to:-
# print student who are only in  english not in history.
# show te count of such student.
english_student={"raju","puja","sona","rani"}
history_student={"sona","simran","ravi","raju"}
All_student=english_student-history_student
print("Total unique student :-", len(All_student))
print("only english students :",All_student)
# symmetric_difference ():- return a ne set contaning elements that are in either of the sets ,but not in both.
# syntax:-set1.symmetric_difference(set2)
#common elements are removed.
v={1,2,3,4,5}
b={6,7,8,3,4}
print(v.symmetric_difference(b))
print("use symbol:-", v^b)
print(b.symmetric_difference(v))
print("use symbol:-", b^v)
# ---------------------------------------------------------question_4-----------------------------------------
# 1-english_student:-stuents enrolled in english class.
# 2-history_student:-stuents enrolled in history class.
# you need to:-
# find student who are in only one group.
# print their names and the total count.
#
english_student={"raju","puja","sona","rani"}
history_student={"sona","simran","ravi","raju"}
All_student=english_student^history_student
print("Total unique student :-", len(All_student))
print("only english students :",All_student)
# issubset():-The issubset() method checks if all elements of one set are present in another set.
# It returns True if it is a subset, else False.
# syntax:-set1.issubset(set2)
# Using ⊆ Symbol Logic (Maths Style):
# {1, 2} ⊆ {1, 2, 3} ✅ Yes
# {1, 2, 5} ⊆ {1, 2, 3} ❌ No
# issubset() method यह जाँचता है कि क्या एक सेट के सभी तत्व (elements) दूसरे सेट में मौजूद हैं या नहीं।
# अगर सभी तत्व मौजूद हैं, तो यह True लौटाता है।
# अगर कोई भी तत्व गायब है, तो यह False लौटाता है।
a = {1, 2,}
b = {1, 2, 3, 4}
print( "a is the subset of b", a.issubset(b))  
print("b is the subset of a",b.issubset(a))   

#1
a = {1, 2,3,4}
b = {1, 2, 3, 4}
print( "a is the subset of b", a.issubset(b))  
print("b is the subset of a",b.issubset(a))   
#2
a = {1, 2,5}
b = {1, 2, 3, 4}
print( "a is the subset of b", a.issubset(b))  
print("b is the subset of a",b.issubset(a))   
#3
basic_skills = {"HTML", "CSS"}
full_stack_skills = {"HTML", "CSS", "JavaScript", "React", "Node.js"}
print(basic_skills.issubset(full_stack_skills)) 

# ---------------------------------------------------------question_5-----------------------------------------
# required_skills = {"Python", "SQL"}
# candidate_skills = {"Python", "SQL", "Excel", "PowerBI"}
# Check if the candidate has all required skills using issubset().

required_skills = {"Python", "SQL"}
candidate_skills = {"Python", "SQL", "Excel", "PowerBI"}
print("Candidate eligible :-",required_skills.issubset(candidate_skills))
# issuperset:- The issuperset() method checks whether a set contains all elements of another set.
# issuperset() method यह जांचता है कि क्या एक सेट (Set) दूसरे सेट के सभी तत्वों को शामिल करता है।
# Returns True if it does, otherwise False
# अगर सभी तत्व शामिल हैं → True,
# नहीं हैं → False
# syntax:- set1.issuperset(set2)
a = {1, 2, 3, 4,5}
b = {2, 3,}
print(a.issuperset(b))  
print(b.issuperset(a))  
#  2
full_skills = {"Python", "SQL", "Excel", "PowerBI"}
required_skills = {"Python", "SQL"}
print(full_skills.issuperset(required_skills)) 
#-------------------------------------------------------------------------question_6----------------------------------------
# Task: Check if admin_permissions is a superset of user_permissions.
admin_permissions = {"read", "write", "delete", "edit"}
user_permissions = {"read", "write"}
print("admin_permissions is a superset of user_permissions :-", admin_permissions.issuperset(user_permissions))
# isdisjoint():- The isdisjoint() method checks whether two sets have no common elements.
# If they have nothing in common, it returns True, otherwise False.
# isdisjoint() method यह जांचता है कि दो सेटों में कोई भी सामान (common) तत्व है या नहीं।
# अगर कोई भी सामान्य तत्व नहीं है → True
# अगर कोई भी एक सामान तत्व है → False
# syntax:-set1.isdisjoint(set2)
# Returns True if sets are completely separate
# Returns False if there is even one common element
a = {1, 2, 3}
b = {4, 5, 6}
c = {3, 6}
print("A is the isdisjoint B:-", a.isdisjoint(b))  
print("A is the isdisjoint C:-", a.isdisjoint(c))  
#-------------------------------------------------------------------------question_7----------------------------------------
# Task: Check if both activity sets are disjoint or not using isdisjoint().
weekend_activities = {"Swimming", "Reading", "Cycling"}
weekday_activities = {"Coding", "Reading", "Gym"}
print("Any common activity? :-",weekend_activities.isdisjoint(weekday_activities))
# 2
weekend_activities = {"Swimming", "Reading", "Cycling"}
weekday_activities = {"Coding", "Gym"}
print("Any common activity? :-",weekend_activities.isdisjoint(weekday_activities))

#upadte():-method adds elements from another set(or iterable) to the current set.
# syntax:-set1.update(set2)
# it is changes the original set.
# Adds only unique elements(no duplicate) 
# it is accepts any iterable(set,list tuple,string)
my_skills={"html","css"}
new_skills={"javascript","css","React"}
my_skills.update(new_skills)
my_skills|=new_skills
print("update my skills:-",my_skills)
print("update my skills using symbole :-",my_skills)
# it is accepts any iterable(set,list tuple,string):-
a={20,30}
a.update([1,2])
a.update("67")
a.update((5,6))
print("using iterable :-",a)
# add():-the add() method adds an element to the set.
# if the element already exists,the add() method does not add the element.
# syntax:-set.add(element)
students={"puja","sona","raju","raja"}
students.add("smita")
students.add("ram")
print("add new students :-",students)
# clear():-the clear() method removes all elemnts in a set.
# set.clear() 
fruits={"apple","banana", "cherry"}
fruits.clear()
print(fruits)
# pop():-the pop() method removes a random item from the set.
# this method return the remove item.
# syntax:-set.pop()
fruits={"apple","banana", "cherry"}
fruits.pop()
print("all remove items show:-",fruits)
# discard():- it is removes the specified item from the set
# syntax:-set.discard(value)
fruits={"apple","banana", "cherry"}
fruits.discard("cherry")
print(" remove specified elements",fruits)
# --------------------------------------------The end----------------------------------------------------------------------------