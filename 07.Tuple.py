#tuple
coordinates = ("x","y")
my_tuple = (10,20,30)
print(my_tuple)
print(type(my_tuple))
#creating a tuple
ET = ()
#tuple with numbers
N = (1,2,3,4,5,6,7,8,9,10)
#tuple with string
S = ("a","b","c","d")
#tuple with float
F = (20.1,1.1,5.6,23.6)
#tuple with mixed datatypes
M = (229,225.78,"darma",True,"false")

a = 10
print(type(a))
b = [10]
print(type(b))
c = (10,)
print(type(c))

#accessing the tuple
A = (10,20,30,40)
print(A[0])
print(A[1])
print(A[2])
print(A[3])
print(A[-1])
print(A[-2])
print(A[-3])
print(A[-4])
#slicing the tuple
print(A[2:3])
print(A[:2])
print(A[-3:-1])
#count
A = (10,20,20,30,40)                     
b = (A.count(20))
print(b)
#packing and unpacking
t = 1, 2, 3   # packing
a, b, c = t   # unpacking
print(a, b, c)
#converting
lst = [1, 2, 3]
t = tuple(lst)   # list → tuple
print(t)

s = "hello"
t2 = tuple(s)    # string → tuple
print(t2)
t = (10, 20, 30, 40, 50, 60)
print(t[1:4])
t1 = (1, 2, 3)
t2 = (4, 5, 6)
print(t1 + t2)
t = (10, 20, 30, 40, 50)
if 100 in t:
    print(True)
else:
    print(False)
    