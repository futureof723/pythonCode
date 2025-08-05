name_one = "Tyler Mears"
name_two = "Steven Spielberge"

tyler_age = 32
steven_spiel = 65

if tyler_age > steven_spiel:
    print("Tyler is older than", name_two)
else:
    print(name_two, "is older than", name_one)

for i in range(tyler_age):
    print(i + 1)

for i in name_one:
    print(i)

def greet(name):
   print("Hello", name)

greet(name_one)