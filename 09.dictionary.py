# #dictinonary is a inbuild datatype which is used to store multiple values in a single variable
# #dictionary stores the data in the form of key value pairs
# #each key is unique and works as an index to access its corresponding value
# #keys are immutable,[cant be changed once created]
# #dictionary are,ordered,mutable,do not allows the duplicate keys
# my_dict = {
#     "key1" : "sai",
#     "key2" : "siddharth",
#     "key3" : "rakesh",
#     "key4" : "vinay"    
# }
# print(my_dict["key1"])

# biodata = {
#     "name" : "K S D",
#     "branch" : "CSE-AIML",
#     "roll no" : "F2",
#     "college" : "MRCET"
# }
# print(biodata)
# print(biodata["name"])
# print(biodata["branch"])
# print(biodata["roll no"])
# print(biodata["college"])

# #using get() method
# print(biodata.get("name"))
# print(biodata.get("branch"))
# print(biodata.get("roll no"))
# print(biodata.get("college"))
# #pop
# biodata.pop("roll no")
# print(biodata)
# #popitem(): removes the last inserted item from the dictionary
# biodata.popitem()
# print(biodata)
# #clear() : clears the entire dictionary
# biodata.clear()
# print(biodata)
# #updating
# #loops in lists
# a = [10,20,30,40,50]
# for i in a:
#     print(a)
    
#loops in dictionary


biodata = {
    "name" : "K S D",
    "branch" : "CSE-AIML",
    "roll no" : "F2",
    "college" : "MRCET"
}

for i in biodata:
    print(i)
    
    
for i in biodata.values():
    print(i)
    
    
for i in biodata.items():
    print(i)
    
#nested dictionary
students = {
    "s1" : {"name" : "sai", "age" : "17"},
    "s2" : {"name" : "nandhan", "age" : "24"}
}
print(students["s1"]["name"])
print(students["s1"]["age"])
print(students["s1"]["name"])
print(students["s2"]["age"])
print(students["s1"])
print(students["s2"])


