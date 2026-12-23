print('Shape Time')

print('     /|')
print('    / |')
print('   /  |')
print('  /___|')

character_name = 'Miriam'
character_age = '25'

print("There once was a woman named " + character_name + ",")
print("she was " + character_age + " years old.")

character_name = 'Juliet'
print("She really liked the name " + character_name + ",")
print("but she didn't like being " + character_age + " years old.")

anime = 'Jujutsu Kaisen'
print( anime + " is interesting.") # Concatenate strings with + operator #

print('My favorite animes are' , 'BNHA' , 'One Piece' , 'Attack on Titan') # ',' acts as a separator, adds space btw words #

# Learning Functions #
dev = 'Alex'
print(type(dev)) # shows what kind o fdatatype the variable is, <class 'str'> #

age = 12
isinstance(age, int) # checks if variable = datatype, returns True or False #
# add print to line 27 and 30 to see results of 'isinstance' function #
age = 12
isinstance(age, (int, float, str)) # checks if variable = any of the datatypes in the tuple, returns True or False #

# Learning Strings #
my_str = 'A wise man said "Health is Wealth"' # single line #
print(my_str)

my_str_2 = '''A wise man said
    "Health is Wealth"'''   #multi-line with triple quotes #
print(my_str_2)

# Escape Sequences \n - a newline \t - a tab \\ - a single backslash #

# 'in' operator tells True or False if the character exists in the string #
my_str_3 = 'Hello World'
print('Hello' in my_str_3)
print('hello' in my_str_3)

my_str_4 = 'Hello World'
print(len(my_str_4)) # len() function returns the length of the string #

my_str_5 = 'Hello World'
print(my_str_5[3]) # prints the character at index 3, which is 'l', negative starts from the back #

# Concatenation #
name = 'John Doe'
age = 26

name_and_age = name + ' ' + str(age)
print(name_and_age) # John Doe 26
name = 'John Doe'
age = 26

name_and_age = name + str(age)
print(name_and_age) # John Doe26

# String Methods #
lace = 'hello Jason'
uppercase_lace = lace.upper() # makes everything UPPERCASE, capitalize makes first letter capital, title for each word #

print(uppercase_lace)

mace = 'hello Jason'
replace_mace = mace.replace('Jason', 'Mason') # replaces what was there before #

print(replace_mace)




