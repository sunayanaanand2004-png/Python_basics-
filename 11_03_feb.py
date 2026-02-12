# WAP to show all the opearation of the calculator using function 
# def add(a,b):
#     return a+b
# def sub(a,b):
#     return a-b
# def mul(a,b):
#     return a*b
# def div(a,b):
#     return a/b
# def mod(a,b):
#     return a%b
# def power(a,b):
#     return a**b
# def calculator():
#     choice=int(input("Enter your choice:"))
#     if choice==7:
#         return
#     a=int(input("Enter the first number: "))
#     b=int(input("Enter the second number: "))
#     if choice==1:
#         print(add(a,b))
#     elif choice==2:
#         print(sub(a,b))
#     elif choice==3:
#         print(mul(a,b))
#     elif choice==4:
#         print(div(a,b))
#     elif choice==5:
#         print(mod(a,b))
#     elif choice==6:
#         print(power(a,b))
#     elif choice==7:
#         print(exit())
#     else:
#         print("Invalid Choice")
# calculator()
#WAP to find fibonnacie series of a given number using function
# def fibonacci(n):
#     a=0
#     b=1
#     if n==1:
#         print(a)
#     else:
#         print(a)
#         print(b)
#         for i in range(2,n):
#             c=a+b
#             a=b
#             b=c
#             print(c)
# n=int(input("Enter the number: "))
# fibonacci(n)
#WAP to find wheather the number is amstrong number or not using function
# def amstrong(n):
#     length=len(str(n))
#     sum=0
#     temp=n
#     while temp>0:
#         digit=temp%10
#         sum+=digit**length
#         temp//=10
#     if n==sum:
#         print("Amstrong Number")
#     else:
#         print("Not an Amstrong Number")
# n=int(input("Enter the number: "))
# amstrong(n)

#WAP to find factorial of a number using function
# def factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     return fact 
# n=int(input("Enter the number: "))
# print(factorial(n))   
# 
# #wap to rpint all the prime index of a list and store the index element in a separated list
# my_list=[1,2,3,4,5,6,7,8,9,10]
# prime_index=[]
# for i in range(len(my_list)):
#     if i>1:
#         for j in range(2,i):
#             if i%j==0:
#                 break
#         else:
#             prime_index.append(i)
# print(prime_index)  
