# a=[1,True,10.5,-7,2+5j,50.7]
# print(type(a))
# print(len(a))
# #print all the negative odd index value
# print(a[1:6:2])


# print(a[4])
# b=a.index(10.5)
# print(b)
# print(a[-3:-1]) #left side should be smaller than right side
# print(a[1:4:2])
#pop() last element will be removed if i want to remove the element then i have to pass the index
# a.pop(3)
# print(a)

# b=a.copy()
# print(b)
# #cont
# a.count(10.5)
# print(a)
# fruits=['peach',watermelon','apple','mango'] wap to check which element in the list consist of charecter G init
# fruits=['peach','watermelon','apple','mango']
# for i in fruits:
#     if 'g' in i:
#         print(i)
#WAP to check wheathetr thre elements in the list contains vowels or not and store all the elements that contains vowel in the list 
# list=["bshl","subhanakr","smn","prabhu","attaul"]
# vowels=['a','e','i','o','u']
# new_list=[]
# for i in list:
#     for j in i:
#         if j in vowels:
#             new_list.append(i)
#             break
# print(new_list)     
# b=list(a)
# b[2]=False
# a=tuple(b)
# print(a)
#append 2 element in the tupple and print the tupple using append method
# b=b.append(2)
# print(b)

# a={0,False,1,True,10.5,-7,2+5j,50.7,10.5}
# print(len(a))
# b={'ram',1,-7,'elon'}
# c=a.union(b)
# print(c)
# d=a.intersection(b)
# f=a.difference(b)
# g=a.symmetric_difference(b)
# print(d)
# print(f)
# print(g)
# dict={
#     'name':'shibananda',
#     'roll':101,
#     'branch':'it',
# }
# print(dict)
# print(type(dict))
# print(len(dict))
# a=dict.keys()
# print(a)
# a["year"]=2021
# print(a)
a=['ram',1,[1,2,3],10,5,20,[-27,20.7]]
print(a[2][1])

#WAP to check wheather a key is already exist in the dictionary or not
#WAP to find seconnd largest element in the list of integer 
#WAP to find common elements among three sets 
#WAP that inverse the keys and values of the dictionary .If multiple values have the samee value store the keys in a list 
#WAP to check wheather there are duplicate elements present in a set or not 
#WAP to print all the prime indexes of the list and store them in a separate list 
#WAP shruti,artuti ,salman,henery,kohli are five friend . to plan a trip to shimla.among them arushi falls sick,use this list method
#1. discard arushi from list
#2. add a new friend to the list rakesh and divya 
#3.position of salman in the list
#4. ADD your name in between second and third position
#5.print the uppdated final list and skip on
