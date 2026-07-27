# 1. Create a list of numbers and add 5 to each element. Store the result in a new list.
list = [1, 2, 3, 4, 5]
list1 = [x + 5 for x in list]

print(list1)

#2. Find the sum of all elements in a list using arithmetic operators
li =[1,2,3,4]
total =sum(li)
print(total)

#3. Check if 'apple' exists in the list ['apple', 'banana', 'mango'] using membership operator.
l2 = ['apple', 'banana', 'mango']

if 'apple' in l2:
    print("Present")

#4. Create two lists with same values and check if they are identical using identity operator
a =[4,5,6]
b =[4,5,6]
print(a == b)

#5. Assign one list to another variable and check if both refer to same object using identity opertor
c =[7,8,9]
d =c
print(d)
print(c==d)

#6. Check if both 'apple' and 'mango' exist in a list using logical operator.
 
fruits =[ 'apple', 'banana' ,'mango']
if "apple" and "mango" in fruits:
    print("yes")

#7. Create a tuple of numbers and find the total sum.
t =(1,2,3,4,5)
total= sum(t)
print(total)

#8. Check if number 10 exists in the tuple (5, 10, 15, 20).
t1=(5, 10, 15, 20)
if 10 in t1:
    print("yes")

#9. Compare two tuples using identity operator.
t2 =(8,9,10)
t3 =(6,7,8)
print(t2==t3)

#10. Check if both 5 and 15 exist in a tuple using logical operator.
tup =(5,10,15,20,25)
if 5 and 15 in tup:
    print("yes")
    
# 11. Create a set and multiply each element by 2 and store in a new set.
s = {1, 2, 3, 4, 5}
new_set = {x * 2 for x in s}
print(new_set)
# 12. Check if 'dog' exists in set {'cat', 'dog', 'lion'}.
set= {'cat', 'dog', 'lion'}
if "dog" in set:
    print("yes")
# 13. Compare two sets and check identity.
s1= {1, 2, 3, 4, 5}
set= {'cat', 'dog', 'lion'}
print(s1==set)
# 14. Check if both 'cat' and 'lion' exist in set using logical operator.
ani ={'cat', 'lion' ,'elephant','tiger'}
if "cat" and "lion" in ani:
    print("yes")

# 15. Create a dictionary with salary and increase salary by 5000 using arithmetic operator.
employee = {
    "name": "shahistha",
    "salary": 45000
}

# increase salary by 5000
employee["salary"] = employee["salary"] + 5000

print(employee)
# 16. Check if key 'age' exists in dictionary {'name':'John', 'age':25}.
bio={'name':'John', 'age':25}
if "age" in bio:
    print("yes")

# 17. Check if value 'Python' exists in dictionary {'course':'Python', 'duration':6}.
course={'course':'Python', 'duration':6}
if 'Python' in course:
    print("yes")

# 18. Compare two dictionaries using identity operator.
bio={'name':'John', 'age':25}
course={'course':'Python', 'duration':6}
print(bio==course)
# 19. Assign one dictionary to another variable and check identity.
course={'course':'Python', 'duration':6}
py=course
print(py)
# 20. Check if both keys 'name' and 'age' exist in dictionary using logical operator.
set={'name':'John', 'age':25}
if "name" and "age" in set:
    print("yes")