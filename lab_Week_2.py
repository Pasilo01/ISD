#%%
age = 16
age_group = "child"

if age > 18:
    age_group = "adult"

print(f"The age group is {age_group}\n")


age = 19
age_group = "chilg"

if age > 18:
    age_group = "adult"

print(f"The age group is {age_group}\n")
#%%
# Exercise 4 - if-else conditionals

wind_speed = 30

if wind_speed < 10:
    print("It is a calm day")
else:
    print("It is windy day")


wind_speed = 7

if wind_speed < 10:
    print("It is a calm day")
else:
    print("It is windy day")

#%%
# Exercise 5: if-elif - else conditionals

grade = 77

if grade < 50:
    print("You failed")
elif grade < 60:
    print("You passed")
elif grade < 70:
    print("You got a good pass")
else:
    print("You got an excellent pass")
#%%
# Exercise 6: summary tasks

temperature1 = 50
temperature2 = 60

if temperature1 == temperature2:
    print("We are finished")
else:
    print("The weather is normal")


#%%
# Section 2: Python lists

# Exercise 1: Creating a list
integer_list = [1,2,3,4,5]
string_list = ["apple", "banana", "orange", "grape"]
empty_space = []
list_with_different_types = [1, "two", 3.0, True]

person_1_age = 20
person_2_age = 30

string_list[0]
# Creating a list based on variables
age_list = [person_1_age, person_2_age]

list_within_a_list = [["red", "green", "blue",], ["yellow", "orange", "purple"]]

# Task 1

city_list = ["Glasgow", "London", "Edinburgh"]

# Exercise 2: Accessing a list
The_third_item = city_list[2]
print("The third item", city_list[2])

The_last_two_item = city_list[1:3]
print("The last two item", city_list[1:3])

# Exercise 3: Modifying a list
string_list[0] = "pear"
print(string_list)
string_list.append("orange")
print(string_list)

city_list.append("Manchester")
print(city_list)
city_list[1] = "Birmingham"
print(city_list)

# Exercise 4

colours = ["blue", "black", "white"]
print(colours)
print(colours[1])
colours[0] = "red"
print(colours)
print(len(colours))

if "red" in colours:
    print("red")
else:
    print("white")

select_colours = colours[1:3]
print(select_colours)

#%%
# Section 3: Python Loops
# Exercise 1: while loops

i = 0
while i < 5:
    print(i)
    i += 1
print("\n")

#%%
# Exercise 2: For Loops
# Task: print items in the city_list

for fruit in string_list:
    print(fruit, "fruit")
print(city_list)
print("printing cities in city_list using a for loop")
for city in city_list:
    print("city:", city)
print("\n")

# Exercise 3: Loop Keywords - range, break, continue
# Task: print the numbers from 0 to 4 using a for loop in the range.
for i in range(-5, 5):
    print(i)
print("\n")
print("Printing numbers from 0 to 4 using range")
for i in range(5):
    print(i)
print("\n")

#%%
# Refactored printing numbers from 0 to 4 using range and for loop breaking at 3.
for i in range(5):
    if i == 2:
        break
    print(i)
print("\n")
print("Printing numbers from 0 to 4 using range and for loop breaking at 3:")
for i in range(5):
    if i == 4:
        break
    print(i)
print("\n")

#%%
# Refactored printing number from 0 to 4 using range, continue, and for loop breaking at 3.
print("PRINTING NUMBERS FROM 0 TO 4 USING RANGE SKIPPING 2")
for i in range(5):
    if i == 2:
        continue
    print(i)
print("\n")

#%%
# Exercise 4: Summary Tasks
# Task - Even Numbers
print("Printing the even numbers in range of 10")
numbers = range(10)
for i in numbers:
    if i % 2 == 0:
        print(i)
# Sum of Squares
sum_of_squares = 0
for i in range(1, 6):
    sum_of_squares += i ** 2
    print("Sum of squares from 1 to 5", sum_of_squares, "\n")

# Countdown
print("Printing countdown from 10 to 1:")
countdown = 10
while countdown > 0:
        print(countdown)
        countdown -= 1
print("Liftoff\n")
#%%
# Section 4: Obtaining User Input
# Example

user_input = input("Enter firstname: ")
print("You entered:", user_input)

age = input("How old are you? ")
age = int(age) # converting age to integer

next_year_age = age + 1
print("Next year, you will be", next_year_age, "years old.")


# Task 1: User input and conditional statements
age = int(input("Enter your age:"))
if age < 18:
    print("You are a minor")
elif age <= 65:
    print("You are an adult")
else:
    print("Yoy are a senior citizen")
print("\n")

# Task 2: Temperature Converter

celcius_input = float(input("Enter the temperature in celcius: "))
degree_fahrenheit = (celcius_input + 9/5) + 32
degree_kelvin = celcius_input + 273.15
print(f"{celcius_input} degree celcius is equal to {degree_fahrenheit:.2f} Fahrenheit.")
print(f"{celcius_input} degree celcius is equal to {degree_kelvin:.2f} Kelvin")

# Extra Task: Convert temperayure from celcius to Fahrenheit and Kelvin.
scale = ["C", "F", "K"]
temperature_scale = ("Enter the temperature scale you want to convert from: \n 'C' celcius \n 'F' Fahrenheit \n 'K' Kelvin \n ")
temperature_scale = input(temperature_scale).strip().upper()
if temperature_scale not in scale:
    print("Invalid scale. Please enter 'C', 'F', 'K'.")
    exit
temperature_input = input(f"Enter the temperature in {temperature_scale}: ")
if scale.index(temperature_scale) == 0: 
    degree_celcius = float(temperature_input)
    degree_fehrenheit = {degree_celcius * 9/5} + 32
    degree_kelvin = degree_celcius + 237.15
elif scale.index(temperature_scale) == 1:
    degree_fahrenheit = float(temperature_input)
    degree_celcius = (degree_fahrenheit - 32) * 5/9
    degree_kelvin = (degree_fahrenheit + 459.67) * 5/9
elif scale.index(temperature_scale) == 2:
    degree_kelvin = float(temperature_input)
    degree_celcius = degree_kelvin - 273.15
    degree_fahrenheit = (degree_kelvin - 273.15) * 9/5 + 32

print("Temperature Conversion Reslts:")
print(f"{degree_celcius} degree celcius")
print(f"{degree_fahrenheit} degree fahrenheit")
print(f"{degree_kelvin} degree kelvin")







age = 16
age_group = "child"

if age > 18:
    age_group = "adult"

print(f"The age group is {age_group}\n")


age = 19
age_group = "chilg"

if age > 18:
    age_group = "adult"

print(f"The age group is {age_group}\n")

# Exercise 4 - if-else conditionals

wind_speed = 30

if wind_speed < 10:
    print("It is a calm day")
else:
    print("It is windy day")


wind_speed = 7

if wind_speed < 10:
    print("It is a calm day")
else:
    print("It is windy day")

# Exercise 5: if-elif - else conditionals

grade = 77

if grade < 50:
    print("You failed")
elif grade < 60:
    print("You passed")
elif grade < 70:
    print("You got a good pass")
else:
    print("You got an excellent pass")

# Exercise 6: summary tasks

temperature1 = 50
temperature2 = 60

if temperature1 == temperature2:
    print("We are finished")
else:
    print("The weather is normal")


#%%
# Section 2: Python lists

# Exercise 1: Creating a list
integer_list = [1,2,3,4,5]
string_list = ["apple", "banana", "orange", "grape"]
empty_space = []
list_with_different_types = [1, "two", 3.0, True]

person_1_age = 20
person_2_age = 30

string_list[0]
# Creating a list based on variables
age_list = [person_1_age, person_2_age]

list_within_a_list = [["red", "green", "blue",], ["yellow", "orange", "purple"]]

# Task 1

city_list = ["Glasgow", "London", "Edinburgh"]

# Exercise 2: Accessing a list
The_third_item = city_list[2]
print("The third item", city_list[2])

The_last_two_item = city_list[1:3]
print("The last two item", city_list[1:3])

# Exercise 3: Modifying a list
string_list[0] = "pear"
print(string_list)
string_list.append("orange")
print(string_list)

city_list.append("Manchester")
print(city_list)
city_list[1] = "Birmingham"
print(city_list)

# Exercise 4

colours = ["blue", "black", "white"]
print(colours)
print(colours[1])
colours[0] = "red"
print(colours)
print(len(colours))

if "red" in colours:
    print("red")
else:
    print("white")

select_colours = colours[1:3]
print(select_colours)

#%%
# Section 3: Python Loops
# Exercise 1: while loops

i = 0
while i < 5:
    print(i)
    i += 1
print("\n")

#%%
# Exercise 2: For Loops
# Task: print items in the city_list

for fruit in string_list:
    print(fruit, "fruit")
print(city_list)
print("printing cities in city_list using a for loop")
for city in city_list:
    print("city:", city)
print("\n")

# Exercise 3: Loop Keywords - range, break, continue
# Task: print the numbers from 0 to 4 using a for loop in the range.
for i in range(-5, 5):
    print(i)
print("\n")
print("Printing numbers from 0 to 4 using range")
for i in range(5):
    print(i)
print("\n")

#%%
# Refactored printing numbers from 0 to 4 using range and for loop breaking at 3.
for i in range(5):
    if i == 2:
        break
    print(i)
print("\n")
print("Printing numbers from 0 to 4 using range and for loop breaking at 3:")
for i in range(5):
    if i == 4:
        break
    print(i)
print("\n")

#%%
# Refactored printing number from 0 to 4 using range, continue, and for loop breaking at 3.
print("PRINTING NUMBERS FROM 0 TO 4 USING RANGE SKIPPING 2")
for i in range(5):
    if i == 2:
        continue
    print(i)
print("\n")

#%%
# Exercise 4: Summary Tasks
# Task - Even Numbers
print("Printing the even numbers in range of 10")
numbers = range(10)
for i in numbers:
    if i % 2 == 0:
        print(i)
# Sum of Squares
sum_of_squares = 0
for i in range(1, 6):
    sum_of_squares += i ** 2
    print("Sum of squares from 1 to 5", sum_of_squares, "\n")

# Countdown
print("Printing countdown from 10 to 1:")
countdown = 10
while countdown > 0:
        print(countdown)
        countdown -= 1
print("Liftoff\n")

# Section 4: Obtaining User Input
# Example
user_input = input("Enter firstname: ")
print("You entered:", user_input)

age = input("How old are you? ")
age = int(age) # converting age to integer

next_year_age = age + 1
print("Next year, you will be", next_year_age, "years old.")

# Task 1: User input and conditional statements
age = int(input("Enter your age:"))
if age < 18:
    print("You are a minor")
elif age <= 65:
    print("You are an adult")
else:
    print("Yoy are a senior citizen")
print("\n")

# Task 2: Temperature Converter

celcius_input = float(input("Enter the temperature in celcius: "))
degree_fahrenheit = (celcius_input + 9/5) + 32
degree_kelvin = celcius_input + 273.15
print(f"{celcius_input} degree celcius is equal to {degree_fahrenheit:.2f} Fahrenheit.")
print(f"{celcius_input} degree celcius is equal to {degree_kelvin:.2f} Kelvin")

# Extra Task: Convert temperayure from celcius to Fahrenheit and Kelvin.
scale = ["C", "F", "K"]
temperature_scale = ("Enter the temperature scale you want to convert from: \n 'C' celcius \n 'F' Fahrenheit \n 'K' Kelvin \n ")
temperature_scale = input(temperature_scale).strip().upper()
if temperature_scale not in scale:
    print("Invalid scale. Please enter 'C', 'F', 'K'.")
    exit
temperature_input = input(f"Enter the temperature in {temperature_scale}: ")
if scale.index(temperature_scale) == 0: 
    degree_celcius = float(temperature_input)
    degree_fehrenheit = {degree_celcius * 9/5} + 32
    degree_kelvin = degree_celcius + 237.15
elif scale.index(temperature_scale) == 1:
    degree_fahrenheit = float(temperature_input)
    degree_celcius = (degree_fahrenheit - 32) * 5/9
    degree_kelvin = (degree_fahrenheit + 459.67) * 5/9
elif scale.index(temperature_scale) == 2:
    degree_kelvin = float(temperature_input)
    degree_celcius = degree_kelvin - 273.15
    degree_fahrenheit = (degree_kelvin - 273.15) * 9/5 + 32

print("Temperature Conversion Reslts:")
print(f"{degree_celcius} degree celcius")
print(f"{degree_fahrenheit} degree fahrenheit")
print(f"{degree_kelvin} degree kelvin")






