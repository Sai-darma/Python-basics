#syntax
# file = open("filename" , "mode")
#mode = r , w , a , r+ , w+ , a+
# r = read
# w = write
# a = append
# r+ = read and write
# w+ = write and read
# a+ = append and read
file = open("students.txt" , "w+")
file.read()
file.write("\nhello sai")
file.write("\nhello darma")
print("File created and data written successfully")
file.close()
file = open("students.txt", "a+")
file.write("\nhello siddhu")
file.write("\nhello rakesh")
file.close()
print("data appended successfully")
lines = ("hello sai\n" , "hello darma\n" , "hello siddhu\n" , "hello rakesh\n")
file.writelines(lines)
file.close()
print("data written successfully")

