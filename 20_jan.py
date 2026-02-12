#wriyte a programm to print pattern .
# n=5
# for i in range(n,0,-1):
#     for j in range(n-i):
#         print(' ',end='')
#     for j in range(2*i-1):
#         print('*',end='')
#     print()
# for i in range(2,n+1):
#     for j in range(n-i):
#         print(' ',end='')
#     for j in range(2*i-1):
#         print('*',end='')
#     print()

#WAP to take input from the user(decimal) and convert it into binary using loop

# n=int(input('Enter the number: '))
# binary=''
# while n>0:
#     binary=str(n%2)+binary
#     n=n//2
# print(binary)
# # wap to count total number of digits in a number
# n=int(input('Enter the number: '))
# count=0
# while n>0:
#     count+=1
#     n=n//10
# print(count)

# wap to take input from the user and if it is integer then print integer and if it is float then print float

# n=input('Enter the number: ')
# if 'j' in n:
#     print('complex')
# else:
#     print('Integer')
# #WAP WAP to take input from the user(decimal) and convert it into hexadecimal
n=int(input('Enter the number: '))
hexa=hex(n)
octal = oct(n)

print(hexa)    
print(octal)

# #WAP to check the no is prime or not using loop 
# n=int(input('Enter the number: '))
# if n>1:
#     for i in range(2,n):
#         if n%i==0:
#             print('Not prime')
#             break
#     else:
#         print('Prime')

# #WAP to show all the prime numbers between range of two numbers and also display the sum of all these prime numbers 
# n=int(input('Enter the number: '))
# m=int(input('Enter the number: '))
# sum=0
# for i in range(n,m+1):
#     if i>1:
#         for j in range(2,i):
#             if i%j==0:
#                 break
#         else:
#             print(i)
#             sum+=i

# print('Sum of prime numbers:',sum)

# #write a program to check wheater a number is amstrong no or not
# n=int(input('Enter the number: '))
# temp=n
# sum=0
# while n>0:
#     digit=n%10
#     sum+=digit**3
#     n=n//10
# if temp==sum:
#     print('Amstrong')
# else:
#     print('Not Amstrong')

# # wap to display all the even numbers and their sum between 1 to 100

# sum = 0 
# for i in range (1,10):
#     if i%2==0:
#         print(i)
#         sum+=i
# print('Sum of even numbers:',sum)

# #WAP to display all the odd numbers and their sum between 1 to 100

# sum_odd = 0
# for i in range(1,11):
#     if i%2!=0:
#         print(i)
#         sum_odd+=i  
# print('Sum of odd numbers:',sum_odd)

# # wap to display sum of all even and odd numbers between 1 to 100

# sum_all = 0
# for i in range(1,11):
#     sum_all+=i
# print('Sum of all numbers:',sum_all)

# # wap to show the entered year is leap year or not

# year=int(input('Enter the year: '))
# if year%4==0:
#     if year%100==0:
#         if year%400==0:
#             print('Leap year')
#         else:
#             print('Not leap year')

# # WAP to check their wheather the element belongs to the part of an array

# arr=[1,2,3,4,5,6,7,8,9] 
# n=int(input('Enter the element: '))
# if n in arr:
#     print('Element is present')
# else:
#     print('Element is not present')



# #     // WAP to show all the prime numbers between range of two numbers and also display the sum of all these prime numbers 
# # // wrtite a program to check wheater a number is amstrong no or not 
# # // write a program to display with range 1to100 i)all the even numbers and their sum
# # // ii)all the odd numbers and their sum
# # // iii)display sum of all even and all odd number
# # // WAP to check wheather a year is leep year or not 
# # // WAP using membership opearator 
# # // WAP to check their wheather the element belongs to the part of an array














