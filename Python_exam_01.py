#wap to calculate the sum of odd number witthin the range 
# sum=0
# for i in range(1,11):
#     if i%2 !=0:
#         sum +=i
#     print(sum)

# num=[1,2,3,4,5,6,7,8,9,10]
# for i in num:
#     print (i)

#wap to count all the digit of a number using counnt method

# # num=[1,2,3,4,5,6,7,8,9,10]
# # num.count(1)
# print(num.count(1))

# WAP to print the enter year is leap year or not
# year=int(input("Enter the year: "))
# if year%4==0:
#     if year%100==0:
#         if year%400==0:
#             print("Leap Year")
#         else:
#             print("Not a Leap Year")
#     else:
#         print("Leap Year")

# # Python program to check if the given string is a palindrome or not without using function
# n=input("Enter the string: ")
# if n==n[::-1]:
#     print("Palindrome")
# else:
#     print("Not a Palindrome")

#Python program that accepts a word from the user and reverses it
# n=input("Enter the string: ")
# print(n[::-1])

# Python program to count the number of even and odd numbers from a series of numbers user input
# even=0
# odd=0
# n=int(input("Enter the number of elements: "))
# for i in range(1,n+1):
#     if i%2==0:
#         even+=1
#     else:
#         odd+=1
# print("Even numbers: ",even)
# print("Odd numbers: ",odd)


#Python program to display all numbers within a range except the prime numbers.
start=int(input("Enter the start number: "))
end=int(input("Enter the end number: "))
for i in range(start,end+1):
    if i>1:
        for j in range(2,i):
            if i%j==0:
                break
        else:
            print(i)

# Python program to get the Fibonacci series between 0 to 50.
a=0
b=1
print(a)
print(b)
for i in range(2,50):
    c=a+b
    a=b
    b=c
    if c<50:
        print(c)
    else:
        break

# Python program to find the factorial of a number provided by the user.
n=int(input("Enter the number: "))
fact=1
for i in range(1,n+1):
    fact*=i
print(fact)

#  Python program that accepts a string and calculates the number of digits and letters.
n=input("Enter the string: ")
digit=0
letter=0
for i in n:
    if i.isdigit():
        digit+=1
    elif i.isalpha():
        letter+=1
print("Digits: ",digit)
print("Letters: ",letter)

# Python program to create the multiplication table (from 1 to 10) of a number.
n=int(input("Enter the number: "))
for i in range(1,11):
    print(n,"*",i,"=",n*i)

#  Write a Python program that iterates the integers from 1 to 25.

# for i in range(1,26):
#     print(i)
    





