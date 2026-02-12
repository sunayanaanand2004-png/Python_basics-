#wap to return the entire statement using regural expression with valid symbolisation "This is our demo lesson." 


# import re
# str = "This is our demo lesson."
# pattern ="^This is our demo lesson\.$"
# match = re.match(pattern,str)
# if match:
#     print("Matched")
# else:
#     print("Not Matched")

# import re
# f1=open("demo.txt","r")
# str=f1.read()
# f=open("C:\\file\\demo1.txt","r")

# f1=open("demo.txt","a")
# f1.write("This is IT branch")
# f1.close()
# f1=open("demo.txt","r")
# print(f1.read())
# f1.close()

# f1=open("demo.txt","w")
# f1.write("This is a new line ""As I have delated my previous lines")
# f1.close()
# f=open("demo.txt","r")
# print(f.read())

# import os
# os.remove("demo.txt")

# import os
# os.rmdir("C:\\file")    

#WAP using file handeling to check wheather a file exist or not if it is present then delete it .
import os
filename = "demo.txt"
if os.path.exists(filename):
    os.remove(filename)
    print("File deleted successfully")
else:
    print("File does not exist")
#wap to demonstrate how to create a file and write content into it .
import os
filename = "demo.txt"
if not os.path.exists(filename):
    with open(filename, "w") as f:
        f.write("This is a new line")
        f.write("As I have delated my previous lines")
    print("File created successfully")
else:    
    print("File already exists")
    


#wap to demonstrate how to read data from a teexxt file .
#wap to demonstrate how to append content to a existing file .
#wap to check wheather a file exist or not if exist then use the method to create a fresh file .(demo file)







