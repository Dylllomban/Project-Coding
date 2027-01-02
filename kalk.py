# Author: Dylan Lomban
import sys
print ("=======Welcome to the Calculator System======= \n\n============Two Vriables Operations===========")

def calculate(a,b,calcType):
    results = 0
    if calcType == "+":
        results = float(a + b)
    elif calcType =="-":
        results = float(a - b)
    elif calcType =="*":
        results = float(a * b)
    elif calcType =="/":
        results = float(a / b)
    elif calcType == int():
        print ("\nCorrect Your Answers!")
    return results

while True:
    first_number = int (input("\n\n\nPlease input the First number:"))
    count_type = input ("\nPlease input the type of count (+,-,*,/)")
    Second_number = int(input("\nPlease input the Second number:"))
    count_type_two = input ("\nPlease input the type of count (+,-,*,/)")
    third_number = int(input("\nPlease input the third number:"))
    hasil_pertama = calculate(first_number,Second_number, count_type)
    hasil_kedua = calculate(hasil_pertama,third_number, count_type_two)
        

    print ("\n\n\n==================results=====================")
    print (f"\nThe results is {hasil_kedua} ")
    print ("\n==========Thank you for your visiting=========")


# if count_type == "+":
#         results = float(first_number + Second_number)
#         break
#     elif count_type =="-":
#         results = float(first_number - Second_number)
#         break
#     elif count_type =="*":
#         results = float(first_number * Second_number)
#         break
#     elif count_type =="/":
#         results = float(first_number / Second_number)
#         break
#     elif count_type == int():
#         results = ("\nPlease type numbers!")
#         continue
#     else:
#         print ("\nCorrect Your Answers!")
#         continue
