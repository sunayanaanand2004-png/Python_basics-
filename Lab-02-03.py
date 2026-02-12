reg_no = int(input("Enter your 4 digit registration number : "))
mark = int(input("Enter your mark out of 100 : "))
if(int(reg_no/1000) == 1):
    print("A CSE Student\n")
    if(int(reg_no/1000) == 2):
        print("An IT Student\n")
        if(int(reg_no/1000) == 3):
            print("An ETC Student\n")
else:
    print("Invalid Registration Number")

if(mark >= 90):
    print("Your grade is O")
else:
    print("Your grade is not O\n")