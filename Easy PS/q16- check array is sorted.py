'''
● Check if Array is Sorted 
Problem: Write a function to check if an array is sorted in ascending  order.  
Testcase 1: 
Input: [1, 2, 3, 4, 5] 
Output: true 
Explanation: 
The array [1, 2, 3, 4, 5] is sorted in ascending order. 

'''

n=int(input("Enter the size of array:"))
print("Enter the elements of array:")
x=[]

temp=0
for i in range(n):
    num=int(input())
    x=x+[num]
a=[]
for i in range(n):
    a=a+[x[i]]
for k in range(n-1):
    for j in range(n-1-k):
        if a[j]>a[j+1]:
            temp=a[j]
            a[j]=a[j+1]
            a[j+1]=temp
if x==a:
    print(True)
else:
    print(False)
