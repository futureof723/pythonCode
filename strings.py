# This file will contains examples of strings

name = "Tyler"
middle=  " J."
last = " star-platinum"

single_quote = 'string can also be single quote'

multi_line = """
this is a
        multi-line
                quote"""

print(single_quote)
print(multi_line)

# characters can be accessed by index
print("characters can be accessed by index")
print(last[-1])

print("example of string concatenation")
print(name + middle + last)

# repeated a string 3 times
laugh = "Ha" * 3

print(laugh)

print("original:")
date = "08/05/25"

date_split = date.split("/")

print(date)

print("split:")
print(date_split)

joined_date = "/".join(date_split)

print("joined:")
print(joined_date)

# This is how you can replace lines in text
sentence = "Hello my name is bob"
replace_name = sentence.replace("bob", "tyler")
print(replace_name)

# this is how you find a substring
print("This is how you find a substring")
find_name = replace_name.find("tyler")
print("Find returns the first index of the substring which would be t for tyler")
print(find_name)