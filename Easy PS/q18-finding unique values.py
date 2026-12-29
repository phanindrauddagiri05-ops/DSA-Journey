'''
● Find Unique Elements 
Problem: Write a function to find the unique elements in an array  (elements that appear only once). 
Testcase 1: 
Input: [1, 2, 2, 3, 4, 4, 5] 
Output: [1, 3, 5] 
Explanation: 
The unique elements that appear only once in the array are 1, 3, and 5. 

'''

n=int(input("Enter the size of array:"))
print("Enter the elements of array:")
x=[]

temp=[]

for i in range(n):
    num=int(input())
    x=x+[num]
for j in range(n):
    c=0
    for k in range(n):
        if x[j]==x[k]:
            c+=1
    if c==1:
        temp=temp+[x[j]]
print(temp)