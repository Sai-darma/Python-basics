
a = {1,2,3,4,5,6,7,8}
b = {3,2,1,6,5,4,8,7}
if a == b:
    print(True)
a = {1,1,1,2,3,4,4,4,5,5,6,6,7,7,8,8,9}
print(a) # output {1,2,3,4,5,6,7,8,9}
# we cannot directly access the element using index but can access by using loops
A = {"rajinikant","snake king","upendra"}
for role in A:
    print(role)
#adding an element in set
S = {12,18,20,}
S.add(25)
S.update({34,29})
print(S)
C ={1,5,3,3,8,6,9}
C.clear()
#difference
a = {1,2,3,4}
b = {3,4,5,6}
print(a - b)
print(b - a)
#symmetric difference
a = {1,2,3,4}
b = {3,4,5,6}
print(a ^ b) # (1,2,3,4)
#union
a = {1,2,3,4}
b = {3,4,5,6}
print(a.union(b))
s = {1,2,3,4,45,56,7,8,9}
print(len(s))
print(max(s))
print(min(s))
