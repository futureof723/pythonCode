# This file with be an example of tuples

# this is how to declare a tuple
my_tuple = ()

new_tuple = (3,5)

addition = new_tuple[0] + new_tuple[1]
print(addition)

# defining a function that returns value for addition and subtraction
def add_sub(enter_tuple):
    return enter_tuple[0] + enter_tuple[1], enter_tuple[0] - enter_tuple[1]

result = add_sub(new_tuple)

print(result)

# Tuples can also be strings and characters or mixed data type

# example of strings

tuple_of_strings = ("hello", "my", "name", "is", "mud")

print(tuple_of_strings)

tuple_of_mixed = ("tyler", 16, "M", 3.14)

print(tuple_of_mixed)
