kalkicast = ["prabhas","deepika padukone","kamal hasan","mrinal pandey"]
print(kalkicast)

kalkicast.append("deesha patane")
print(kalkicast)

kalkicast.extend("vijay")
print(kalkicast)

kalkicast.insert(0,"devarakonda")
print(kalkicast)

kalkicast.remove("kamal hasan")
print(kalkicast)

kalkicast.pop(1)
print(kalkicast)

kalkicast.clear()
print(kalkicast)

list1 = [20.4,12.4,6.7,89.9] #FLOAT
print(list1)

list2 = ["sai","darma","siddhartha","rakesh"] #string
print(list2)

list3 = [True,False,True,True] #boolean
print(list3)

list4 = [20,5.6,"harry",True,"false"] #mixed
print(list4)

list5 = [10,20,30,40,50] #interger
print(list5)

#index
list = [10,20,30,40,50]
list2 = [10,1,20,2,30,3,40,4,50,5]
list3 = ["apple", "bananna" , "mango"]
list4 = [True,False,True,False]
print(list2)


#Accessing Element in ;lis 
#Accessing Elments are reciving a value stored a perticuler position using 
#index  valuse .
#index are started from 0 to n-1
my_list = [10, 20, 30, 40, 50, 60]
print(my_list[1:4])      
print(my_list[:3])       

print(my_list[::2])     
print(my_list[-3:]) 

# mathametical operation 
# 1. concitination :which joins two diffrent lists 
a = [1,2]
b = [5,8]
c = a+b
# 2.Representation : Reports the list multiply ti,es 
a = ["hi","hello"]
n = int(input("Enter the n value :"))
print(a*n)
# searching and checking
a = [2,4,6,2,8,10,12,14]
if 2 in a:
    print("yes the item is present in a")
    
# not in operator

if 3 not in a:
    print("yes 3 is not in a")
    
print(a.index(8))
print(a.count(2))

st = [25,12,5,31,18,7,45,8,55,68]
st.sort()
print(st)
st.reverse()
print(st)

# copying the list
Frd1 = ["A","B","D","C","B","E","F","G","A","D","E"]
Frd2 = Frd1.copy()
Frd2[2] = "C"
print(Frd2)

x = int(input("enter the multiple value"))
print(x) = ['10','20','30','40','50']
#list = ['10','20','30','40','50'] #interger value

# accessing values using for loop
cars = ["thar","jaguar","bmw","audi"]
for car in range(0,4):
    print("cars=",car)
    
# using index for loop
cars = ["thar","jaguar","bmw","audi"]
a = len(cars)
print(a)
for i in range(0,a):
    print("cars=",i,cars[i])
    
#adding elements using for loop
cars = ["thar","jaguar","bmw","audi"]
list1 = []
for i in range(0,4):
    print("list1=",i,cars[i])

list1 = []
n = int(input("enter the n value: "))
for i in range(0,n):
    a = input("enter the value: ")
    list1.append(a)
print(list1)

list1 = []
n = int(input("enter the n value: "))
for i in range(0,n):
    a = input("enter the value: ")
    list1.append(a)
print(list1)

sum = 0
list1 = [10,20,30,40,50]
for i in list1:
    sum+=i
print(sum)

sum ="P"
list1 = ["Y","T","H","O","N"]
for i in list1:
    sum+=i
print(sum)

#FIND THE MAXIMUM AND MINIMUM VALUES FROM LIST WITHOUT USING max() and min()
list = [24,10,5,20,56,30,40,38,50]
list.sort()
print("the maximum value",list[0])
print("the maximum value",list[8])

list = [52,7,18,12,17,35,45,17,229,227,39]
max = list[0]
min = list[0]

for num in list:
    if num > max:
        max = num
    if num < min:
        min = num
print(max)
print(min)

#searching_names

names = ["ravi","rakesh","raju","rohan"]
searching_names = input("enter the name: ")
found = False
for i in names:
    if searching_names == i:
        found = True
        
if found:
    print("yes")
else:
    print("no")

#even or odd numbers

numbers = [1,2,3,4,5,6,7,8,9,10]
count_num = int(input("enter the number: "))
found = False
for i in numbers:
    if count_num%2 == 0:
        found = True
if found:
    print("EVEN")
else:
    print("ODD")

#count of  even or odd numbers

numbers = [1,2,3,4,5,6,7,8,9,10]
evn_cnt = 0
odd_cnt = 0
for i in range(len(numbers)):
    if numbers[i]%2 == 0:
        evn_cnt += 1
    else:
        odd_cnt += 1
print("number of even numbers are:",evn_cnt)
print("number of odd numbers are:",odd_cnt)

#reversing the list without reverse
numbers = [1,2,3,4,5,6,7,8,9,10]
i = len(numbers)
r_list = []
for i in range(i-1,-1,-1):
    r_list.append(numbers[i])
print(r_list)

#separating positive and negative values
list1 = [-1,5,7,1,-3,-19,10,-45]
positive_list = []
for i in range(len(list1)):
    if list1[i] > 0:
        positive_list.append(list1[i])
print(positive_list)

#multiply each element in the list
numbers = [56,23,7,8,45,15,76,65,29]
m = int(input("enter the number to be multiplied : "))
after_multiplication = []
for i in numbers:
    after_multiplication.append(i*m)
print(after_multiplication)
