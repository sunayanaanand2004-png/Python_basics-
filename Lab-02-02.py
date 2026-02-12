cgpa = float(input("Enter CGPA : "))
attendance = int(input("Enter attendance : "))

if(cgpa >= 9.00 and  attendance >= 90):
    print("Qualified to IIT")
elif(cgpa >= 9.0 or attendance >= 90):
    print("Qualified for NIT")
elif(not cgpa or not attendance):
    print("Qualified for VSSUT")
else:
    print("Not qualified for BTech")


