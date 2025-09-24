# def greet(name):
#     print("hello",name)
# greet("sai")  
# #same task without function
# name = "sai" #here name is input value
# #sai is the value for the paremeter (argument)
# print("hello",name)

# #TYPES OF FUNCTIONAL ARGUMENTS

# #A. positional argument
# #when we pass argument in the same order as the functional parameter,they are called positonal argument

# def greet(name,rollno): #value store
#     print("hello",name,"your rollno is",rollno) #execute the line
# greet("sai","F2")  #function calling

# #B. keyword argument
# #when we pass a value or argument by writing the parameter(variable = value),they are called as keyword argument
# def greet(name,rollno): #value store
#     print("hello",name,"your rollno is",rollno) #execute the line
# greet(name="sai",rollno="F2")  #function calling

# #C. default argument:
# #when a parameter has default value (assigning the value in parameter)in the function definition,it becomes a default argument
# def greet(name="student"):
#     print("hello",name)
# greet() 
# greet(name="sai")

# #variable length argument:
# #sometimes we dont know how many arguments will be passed to a function.
# #python provides two special ways to handle this.
# #1 *arg:(variable-length argument):
# #collects multiple values into a tuple.
# #L = 10,20,30,40,50

# def sum1(*List1):
#     sum2 = 0
#     for i in range(len(List1)):
#         sum2 = sum2 + List1[i]
#     print(sum2)
#     print(type(List1))
# sum1(10,20,30,40,50)

# #2 **kwargs(keyword variable length argument)
# #collect multiple key value pair into a dictionary
# def details(**info):
#     for key,value in info.items():
#         print(key, ":" ,value)
# details(name = "sai", rollno = "F2", branch = "CSM")

# #scope of the variable
# #the scope of the variable means the part of the program where that variable can be accessed or used
# #In python,variables can be local and global, depending on where they are created
# #local variable:
# #A variable declared inside a function is called a local variable
# #It exists only while the function is running
# #It cannot be used outside that function
# #Global variable:
# #A variable declared outside all funtion is called a global variable.
# #It can be accessed anywhere in the progarm(inside or outside funtions) 
# #example 1
# x = 10 #global variable
# def var1():
#     x = 5 #local variable
#     print("inside var1 function",x)
# #example 2
# var1()
# def var2():
#     print("inside var2 funxction",x)
# var2()

# print("outside function",x)
 

# def squ(a):
#     print(a*a) #25
# squ(5)

# #lambda function
# squ = lambda a:a*a
# print(squ(5)) #25

#factorial
#5! = 5*4*3*2*1
def factorial(n):
    fact = 1 
    for i in range(1,n+1,1):
        fact = fact * i
    print(fact)
factorial(5)
factorial(4)
factorial(6)
#recursive
def Rfactorial(n):
    if n == 0: # base case
        return 1
    else:
        return n * Rfactorial(n-1) # recursion case
Rfactorial(5)

def greet():
    print("hello")
    return greet()
greet()
