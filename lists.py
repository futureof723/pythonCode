# Here are some examples of lits in python 3

# this is how you initialize an empty list
# notes the brackets
empty_list = []

# this is a list of strings
fruits = ["apple", "pear", "kiwi", "banana"]

# printing out each fruit
for fruit in fruits:
    print(fruit)

# this is a list of ints
numbers = [1,2,3,4,5,6,7,8,9]

# printing out list of ints
for i in numbers:
    print(i)

# this is a mixed lists, int and strings
mixed_lists = [1, "2", "three"]

# printing out the values of the mixed lists
for i in mixed_lists:
    print(i)

first_half = [1,2,3,4,5]
second_half = [6,7,8,9,10]

# Constructing a new list of values from 1-10
new_list = second_half + first_half

print(new_list)

# sorting the list since it's out of order
new_list.sort()

# printing the ne wlist
print(new_list)

for i in new_list:
    print(i)

# creating a list of lists
list_of_lists = [[1,2,3], ["Apple", "Orange", "Banana"]]

print(list_of_lists)

print(list_of_lists[0][0],":",list_of_lists[1][0])

# this is an example of slicing
print(new_list[2:5])

print("printing fruits:")
print(fruits)

print("Now we are going to append to the list: ")
print(fruits.append("WaterMelon"))
print("We appended water melon")
print(fruits)

print("New we are are going to insert via index 0")
fruits.insert(0, "tomato")
print(fruits)

print("Now we are going to delete", fruits[3])

fruits.remove(fruits[3])

print("It should be removed now:", fruits)


print("Printing out the length of the list fruits: ", len(fruits))

print("We can even remove a specific element using pop: ")
fruits.pop(3)
print(fruits)

print("Now we are going to reverse the list: ")
fruits.reverse()
print(fruits)

# creating a new list of fruits:
new_fruits = ["strawberry", "pineapple", "nectarine"]

for i in new_fruits:
    fruits.append(i)
    print(fruits)

print("sorting new list of fruits: ")
sorted(fruits)
print(fruits)