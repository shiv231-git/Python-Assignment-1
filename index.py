num =   ["true", False]
print(num)
print(type(num))

# We Store String, Number & Boolien In List Function- use only [] symbols
# Replace the index values

list1 = ["AMAN","SACHIN","Shivam"] #we are replace the index values
print(list1); #we replace sachin to ankush here 
list1[2]="ankush"
list1[0]="Shivam"
list1.append("naveen") #Use append for add new value ( New Vaue Add In Last Of List)
print(list1)

# TUPLE- ordered, immutable (Not Change, Remove)- Use Only () symbols

numbers = (1,2,3,4)

print(numbers)

print(type(numbers))

# SET- Unordered, No Duplicate Values (Use Only {} Symbols), work in numbers and alphatic, No sequence

sets={"a","b","b","b","c",1,2,3,4,4,5,6}
print(sets)

# DICT (dictionary) stores data i key-value pairs- always use : symbol

student={
    "Name":"shivam",
    "age": 24,
    "course":"python"
}

# Print Actual Value From DICT
print(student["age"])


# Artimantic Operaters
# + , - , / , * , %

a = 45
b = 20
c = a + b
d = c + 5
print(d)


a = 40
b = 45

print(a % b)


num1 = 5

num2 = 4-s

print(num1**num2)





















