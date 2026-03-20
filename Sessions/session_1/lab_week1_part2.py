#%%
#Exercise 1 task: Variables and types

var_1 = True
var_2 = 1
var_3 = 3.14159
var_4 = "Hello World"

print(type(var_1))
print(type(var_2))
print(type(var_3))
print(type(var_4))

my_string = "This class covers ISD"
print(my_string)

my_uppercase_string = my_string.upper()
print(my_uppercase_string)

my_lowercase_string = my_string.lower()
print(my_lowercase_string)

my_new_string = my_string.replace("ISD", "Interactive Software Design")
print(my_new_string)

my_string_length = my_string
print(len(my_string_length))

class_name = "ISD"
number_of_students = 20
my_string = "Welcome to the" + class_name + " module. There are " + str(number_of_students) + "students in this class."
print(my_string)

my_string = f"welcome to the {class_name} module. There are {number_of_students} students in this class."
print(my_string)

my_name = "Pascal"
number_of_classes = 3
campus = "Paisley"
my_text = "My nane is" +  my_name + " and I am studying " + str(number_of_classes) + "classes in" +  campus
print(my_text)