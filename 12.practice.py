# #01_problem--> write a program to find the average of all numbers in a list

numbers = [1,2,3,4,5,6,7,8,9,10]
average = sum(numbers)/len(numbers)
print("the average is: ",average)

# #02_problem--> count how many positive, negative, and zero numbers are there in the list
list1 = [-1,5,7,0,1,-3,6,99,0,-1,0,32,-31,-19,10,-45]
positive_cnt = 0 
negative_cnt = 0 
zero_cnt = 0 
for i in range(len(list1)):
    if list1[i] > 0:
        positive_cnt +=1
    elif list1[i] < 0:
        negative_cnt += 1
    else:
        zero_cnt += 1
print("number of positive numbers are:",positive_cnt)
print("number of negative numbers are:",negative_cnt)
print("number of zero numbers are:",zero_cnt)

# #03_problem--> remove duplicate elements from the list
# list1 = [1,1,3,5,7,32,4,4,2,5,7,8,9,8]


# #04 problem--> write a program to separate even and odd into two new lists
list1 = [1,2,3,4,5,6,7,8,9,10]
even_list = []
odd_list = []
for i in range(len(list1)):
    if list1[i]%2 == 0:
        even_list.append(list1[i])
    else:
        odd_list.append(list1[i])
print(even_list)
print(odd_list)

#05_problem--> take the list of names in print the longest names

# List of names
# names = ["sai","ujjwal","satyanarayana","darma"]
# for i in range(len(names))

 
