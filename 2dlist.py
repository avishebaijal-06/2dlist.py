import random
a=[]
for i in range (10):
    a.append(random.randint(10,50))
print (a)
b=[random.randint(10,50) for i in range (10)]
print (b)
print (a+b)
print (a*2)
# by reference
c=a 
c.append(60)
print (a)
# by value
d=a[:]
d.append(55)
print (a,d)
# MATRIX
A=[[1,2],[3,4]]
row=len(A)
column=len(A[0])
B=[]
for i in range (row):
    temp=[]
    for i in range (column):
        temp.append(random.randint(20,40))
    B.append(temp)    
print (B)        