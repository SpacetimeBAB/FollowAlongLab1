# Name: Jeremías Branger
# Date: January 26, 2026
# Desc: This program will show some basic output examples

# Display Intro
print("Welcome to my program")
# An empty print statement will make a blank line
print()
print("Line 2")

# Display your name
print("My name is")
print("Sammy Seahawk")

# The backslash \ in Python is known as the escape character -
# It makes the next character after it not display as a literal
# \n used together inside the "" will make an enter
# for 2 enters must have 2 - \n\n
# Everytime type a \ it only escapes the single next character so \nn
# would make an enter and then show the second n
print("Bye\n")
print("Bye\nn")
print("Bye\n\n")

# Display your name
# Use \n to display on 2 lines but type on only 1 line of code
print("My name is\nSammy Seahawk")

# \t will make a tab
print("My name is\tSammy Seahawk")

# The keyword arg end = will replace the built-in enter with whatever I use here
print("My name is", end = " ")
print("Sammy Seahawk")

print("My name is", end = ".")
print("Sammy Seahawk")

# This is passing 2 args to the print function
# A will make a space in the output by default
print("My name is", "Sammy Seahawk", ".")


# This is a variable called name that is holding the value Sammy
name = "Jeremías"

# The variable cannot be inside the ""
print("My name is", name, ".")

# Using concatenation you can merge 2 strings - only strings
print("My name is", name + ".")

# keyword sep = will change what happens at the comma
print("My name is", name, ".", sep = "*")
print("My name is", name, ".", sep = "\t")
print("My name is ", name, ".", sep = "")

# next we'll see the difference between one ' and double "
print("this displays")
print('So does this')
# You cannot mix them
# print("this will not' - you cannot mix them")

# It really just depends on each programmers style.
# in this class mainly use double "

# Will not work because closes the string
# print('I'm cool!)
# But this will
print("I'm cool!")

# A backslash is used to escape default
print('I\'m cool!')

# Opposite but still works
print("Hello \"John\", how are you")

# This shows a single and double """
print("""I'm cool!""")

# Single line comments vs multi-line comments
"""This
is 
a multi-line
comment"""

# I can type on 2 lines in a single print but display
# on 1 using a " on each line
print("This is written on 2"
      "lines but displayed on 1")

print("This displays on")
print("2 lines")

# Or I can type on 2 lines and display on 2
print("""This displays on
2 lines""")

# Python Literals
# So everything we typed above is what is a
# string literal displaying what we type
# A string can be thought as a word, a number too
print("I'm a string literal - I will display exactly as "
      "typed")
print("2")

# This is an integer
# a whole number like 18 is an int, no decimals
print(2)

# No dif in output but one can be used for math

# Third data type is a float
# Real number with decimal value
print(3.75)


# Practice code

#1 end =
print("I am learning to do cool things with python", end= "")
print("like display on 1 line what is printed on 2 in the program code")

#2 sep =
print("I can even", "put symbols", "between", "the arguments displayed!", sep= " - ")

#3 symbols
print("    *\n   *h *\n  *  e *\n *  l   *\n***  l ***\n  *  o *\n  *  ! *\n  *****")
