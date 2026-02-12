#WAP to calculate the sum of all odd number within a given range 
# n=int(input('Enter the number: '))
# m=int(input('Enter the number: '))
# sum_odd=0
# for i in range(n,m+1):
#     if i%2!=0:
#         sum_odd+=i
# print('Sum of odd numbers:',sum_odd)
#WAP to print a mlutiplication table of a given number
# n=int(input('Enter the number: '))
# for i in range(1,11):
#     print(n,'*',i,'=',n*i)
#WAP to display number from a list using for loop
# list=[1,2,3,4,5,6,7,8,9,10]
# for i in list:
#     print(i)
# #wap to count total no of digit in a number
# n=int(input('Enter the number: '))
# count=0
# while n>0:
#     n=n//10
#     count+=1
# print('Total no of digits:',count)
#WAP to check if the given string is pallindrome or not
# string=input('Enter the string: ')
# if string==string[::-1]:
#     print('Pallindrome')
# else:
#     print('Not Pallindrome')
#WAP that accept a word from the user and reverse it
# string=input('Enter the string: ')
# print(string[::-1])
#wap to check if the given number is amstrong or not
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
#WAP to count the number of even and odd number from a series of numbers
# n=int(input('Enter the number: '))
# m=int(input('Enter the number: '))
# count_even=0
# count_odd=0
# for i in range(n,m+1):
#     if i%2==0:
#         count_even+=1
#     else:
#         count_odd+=1
# print('Total even numbers:',count_even)
# print('Total odd numbers:',count_odd)
#WAP to display all numbers within a range except the prime numbers
n=int(input('Enter the number: '))
m=int(input('Enter the number: '))
for i in range(n,m+1):
    if i>1:
        for j in range(2,i):
            if i%j==0:
                break
        else:
            continue
    print(i)
#WAp to     





