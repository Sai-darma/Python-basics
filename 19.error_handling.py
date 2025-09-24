#zero division error handling
#it is an exception which divides a number by zero
#zeroDivision Error
#Value Error
#Index Error
#Key Error
#Type Error
#File Not Found Error


# Zero division error handling
# try:
#     a = int(input("enter the numerator: "))
#     b = int(input("enter the denominator: "))
#     c = a//b
#     print(c)
# except ZeroDivisionError:
#     print("Error: division by zero is not possible")
    
# #zero division error handling example 2
# try:
#     i = 3
#     n = int(input("enter a number: "))
#     if 1%n==0:
#         print("yes:number is multiple of n")
#     else:
#         print("no:number is not multiple of n")
    
# except ZeroDivisionError:
#     print("Error: division by zero is not possible")

# #Value error handling
# #it is an exception that gives an invalid value
# try:
#     rollno = int(input("enter your roll number: "))
    
# except ValueError:
#     print("Error: given value is not an integer datatype")

# #index error handling

# try:
#     list1 = [10,20,30]
#     n = int(input("enter an index number: "))
#     print(list1[n])
# except IndexError:
#     print("Error: index number is out of range")
    
# #key error handling
# try:
#     dict1 = {"name":"sai","rollno":"F2"}
#     print(dict1["name"])
# except KeyError:
#     print("Error : given key is not present in the dictionary")
    
    
# #type error handling
# try:
#     list = [10,20,30]
#     sum = list + 5
#     print(sum)
# except TypeError:
#     print("Invalid type operation")

#Name error handling
# try:
#     print(mult)
# except NameError:""
#     print("Error: variable not defined")
    
#file not found error handling
try:
    file = open("details.txt","r")
    print(file.read())
except:
    print("Error: file not found")
    
    