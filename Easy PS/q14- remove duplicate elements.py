'''
Remove Duplicates from an Array 
Problem: Write a function to remove duplicate values from an array. 
Testcase 1: 
Input: [1, 2, 2, 3, 4, 4, 5] 
Output: [1, 2, 3, 4, 5] 
Explanation: 
The duplicates 2 and 4 are removed from the array, leaving [1, 2, 3,  4, 5]. 

'''

n=int(input("Enter array size:"))
a=[]
print("Enter the elements of array:")
for i in range(n):
    a+=[int(input())]
b=[]
for j in range(n):
    if a[j] in b:
        continue
    else:
        b=b+[a[j]]

print(b)