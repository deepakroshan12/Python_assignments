#1.Write a Python program to count the number of characters in a string.
Length="Hello World"
print("Number of characters in the string: ", len(Length))
#2.Write a program to convert a string into uppercase and lowercase. 
Name="Deepak Roshan"
print("Uppercase: ", Name.upper())
print("Lowercase: ", Name.lower())
#3.Write a program to reverse a string without using slicing. 
Name = "Deepak"
reverse = ""
for i in Name:
    reverse = i + reverse
print(reverse)
#4.Write a program to count the number of vowels in a given string. 
text = "education"
count = 0
for i in text:
    if i in "aeiou":
        count += 1
print("Vowels count:", count)
#5.Write a program to check whether a string is a palindrome. 
palin = "rotator"
reverse = ""
for i in palin:
    reverse = i + reverse
if palin == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")
#6.Write a program to count the frequency of each character in a string. 
fruite = "banana"
print("b", fruite.count("b"))
print("a", fruite.count("a"))
print("n", fruite.count("n"))
#7.Write a program to remove all spaces from a given string. 
text = "Hello World This Is Python"
result = text.replace(" ", "")
print(result)
#8.Write a program to find the first non-repeating character in a string. 
Repeat = "aabbcde"
for i in Repeat:
    if Repeat.count(i) == 1:
        print("First non-repeating character:", i)
        break
#9.Write a program to check whether two strings are anagrams. 
str1 = "listen"
str2 = "silent"
if sorted(str1) == sorted(str2):
    print("Anagram")
else:
    print("Not Anagram")
#10.Given a sentence, find the longest word without using external libraries. 
sentence = "Hi My name is DeepakRoshan"
words = sentence.split()
longest = max(words, key=len)
print("Longest word:", longest)
#11.Create a list of 10 numbers and print all elements using a loop. 
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
for i in numbers:
    print(i)
#2.Find the largest and smallest number in a list. 
numbers = [10, 50, 20, 80, 5, 90]
print("Largest:", max(numbers))
print("Smallest:", min(numbers))
#3.Calculate the sum and average of all numbers in a list. 
numbers = [10, 50, 20, 80, 5, 90]
total = sum(numbers)
average = total / len(numbers)
print("Sum:", total)
print("Average:", average)
#4.Add a new element to a list using append() and insert(). 
numbers = [10, 20, 30, 40]
numbers.append(50)
print(numbers)
numbers.insert(1, 15)
print(numbers)
#5.Remove duplicate elements from a list. 
numbers = [10, 20, 10, 30, 20, 40]
result = []
for i in numbers:
    if i not in result:
        result.append(i)
print(result)
#6.Find the second-largest number in a list. 
numbers = [10, 50, 30, 90, 70]
numbers.sort()
print("Second largest:", numbers[-2])
#7.Separate even and odd numbers into two different lists. 
numbers = [10, 15, 20, 25, 30, 35]
even = []
odd = []
for i in numbers:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)
print("Even numbers:", even)
print("Odd numbers:", odd)
#8.Merge two lists and sort the final list. 
list1 = [10, 30, 50]
list2 = [20, 40, 60]
result = list1 + list2
result.sort()
print(result)
#9.Find the common elements between two lists. 
list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]
common = []
for i in list1:
    if i in list2 and i not in common:
        common.append(i)
print(common)
#10.Rotate a list to the right by two positions. 
numbers = [10, 20, 30, 40, 50]
rotated = numbers[-2:] + numbers[:-2]
print(rotated)
#1.Create two sets of student names and display their elements. 
students1 = {"Arun", "Bala", "Charan"}
students2 = {"Deepak", "Ezhil", "Farah"}
print(students1)
print(students2)
#2.Add an element to a set using add(). 
students = {"Arun", "Bala", "Charan"}
students.add("Deepak")
print(students)
#3.Remove an element using remove() and discard(). 
numbers = {10, 20, 30, 40}
numbers.remove(20)
print(numbers)
numbers.discard(30)
print(numbers)
#4.Find the union of two sets. 
set1 = {10, 20, 30}
set2 = {30, 40, 50}
print(set1.union(set2))
#5.Find the intersection of two sets. 
set1 = {10, 20, 30}
set2 = {30, 40, 50}
print(set1.intersection(set2))
#6.Find the difference between two sets of employees.
IT = {"Arun", "Bala", "Charan", "Deepak"}
HR = {"Bala", "Deepak", "Ezhil"}
result = IT.difference(HR)
print(result)
#7.Find the symmetric difference between two sets. 
set1 = {10, 20, 30, 40}
set2 = {30, 40, 50, 60}
print(set1.symmetric_difference(set2))
#8.Find common subjects studied by two students.
student1 = {"Python", "SQL", "Java", "HTML"}
student2 = {"Python", "SQL", "C++"}
common = student1.intersection(student2)
print(common)
#9.Check whether one set is a subset of another set. 
set1 = {10, 20}
set2 = {10, 20, 30, 40, 50}
if set1.issubset(set2):
    print("Subset")
else:
    print("Not Subset")
#10.Given a list of email IDs, remove duplicates using a set. 
emails = [
    "a@gmail.com",
    "b@gmail.com",
    "a@gmail.com",
    "c@gmail.com",
    "b@gmail.com"
]
result = set(emails)
print(result)
#1.Create a tuple containing five employee names and print each name. 
employees = ("Arun", "Bala", "Charan", "Deepak", "Ezhil")
for i in employees:
    print(i)
 #2.Access the first, last, and middle elements of a tuple. 
numbers = (10, 20, 30, 40, 50)
print("First:", numbers[0])
print("Middle:", numbers[2])
print("Last:", numbers[-1])
#3.Find the length of a tuple. 
num= (10, 20, 30, 40, 50)
print(len(num))
#4.Count how many times a particular number occurs using count(). 
numbers = (10, 20, 10, 30, 10, 40)
print(numbers.count(10))
#5.Find the index of a given element using index(). 
numbers = (10, 20, 30, 40, 50)
print(numbers.index(30))
#6.Find the maximum and minimum values in a tuple. 
numbers = (10, 50, 20, 80, 5, 90)
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
#7.Convert a tuple into a list, update one element, and convert it back into a tuple. 
numbers = (10, 20, 30, 40)
mylist = list(numbers)
mylist[1] = 100
result = tuple(mylist)
print(result)
#8.Combine two tuples into a single tuple. 
tuple1 = (10, 20, 30)
tuple2 = (40, 50, 60)
result = tuple1 + tuple2
print(result)
#9.Unpack a tuple containing employee details into separate variables. 
employee = (101, "Deepak", 25000)
emp_id, name, salary = employee
print("ID:", emp_id)
print("Name:", name)
print("Salary:", salary)
#10.Find the second-largest number in a tuple. 
numbers = (10, 50, 30, 90, 70)
sorted_numbers = sorted(numbers)
print("Second largest:", sorted_numbers[-2])
#1.Create a dictionary containing employee ID, name, and salary. 
employee = {
    "emp_id": 101,
    "name": "Deepak",
    "salary": 25000
}
print(employee)
#2.Access dictionary values using their keys. 
employee = {
    "emp_id": 101,
    "name": "Deepak",
    "salary": 25000
}
print(employee["name"])
print(employee["salary"])
#3.Add a new key-value pair to an existing dictionary. 
student = {
    "name": "Deepak",
    "age": 23
}
student["city"] = "Chennai"
print(student)
#4.Update an employee's salary. 
employee = {
    "name": "Arun",
    "salary": 20000,
    "city": "Chennai"
}
employee["salary"] = 30000
print(employee)
#5.Delete a particular key using pop(). 
student = {
    "name": "Deepak",
    "age": 22,
    "marks": 90
}
student.pop("age")
print(student)
#6.Count the frequency of each word in a sentence using a dictionary.
sentence = "python java python sql java python"
words = sentence.split()
frequency = {}
for i in words:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1
print(frequency)
#7.Find the key with the maximum value in a dictionary. 
marks = {
    "Arun": 80,
    "Bala": 95,
    "Deepak": 90
}
result = max(marks, key=marks.get)
print("Highest:", result)
#8.Merge two dictionaries. 
dict1 = {
    "name": "Deepak",
    "age": 23
}
dict2 = {
    "city": "Chennai",
    "salary": 25000
}
dict1.update(dict2)
print(dict1)
#9.Create a dictionary from two lists (one containing keys and another containing values). 
keys = ["name", "age", "city"]
values = ["Deepak", 23, "Chennai"]
result = dict(zip(keys, values))
print(result)
#10.Create a student marks dictionary and find the student who scored the highest marks. 
students = {
    "Arun": 85,
    "Bala": 90,
    "Charan": 75,
    "Deepak": 95,
    "Ezhil": 80
}
highest = max(students, key=students.get)
print("Topper:", highest)
print("Marks:", students[highest])