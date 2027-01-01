# Author: Dylan Lomban
import sys
print ("=======Welcome to the Calculator System======= \n\n============Two Vriables Operations===========")
while True:
    first_number = int (input("\n\n\nPlease input the First number:"))
    count_type = input ("\nPlease input the type of count (+,-,*,/)")
    Second_number = int(input("\nPlease input the Second number:"))
    if count_type == "+":
        results = float(first_number + Second_number)
        break
    elif count_type =="-":
        results = float(first_number - Second_number)
        break
    elif count_type =="*":
        results = float(first_number * Second_number)
        break
    elif count_type =="/":
        results = float(first_number / Second_number)
        break
    elif count_type == int():
        results = ("\nPlease type numbers!")
        continue
    else:
        print ("\nCorrect Your Answers!")
        continue

print ("\n\n\n==================results=====================")
print (f"\nThe results is {results} ")
print ("\n==========Thank you for your visiting=========")
