#input (ask for their birth year)
birth_year =int(input("what year you were born in?"))

import datetime 
current_year = datetime.datetime.now().year

age = current_year-birth_year

print("your age is:", age)