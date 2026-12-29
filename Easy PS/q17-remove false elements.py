'''
● Remove Falsy Values 
Problem: Write a function that removes all falsy values from an array.  Falsy values include false, 0, "", null, undefined, and NaN. 
Testcase 1: 
Input: [0, 1, false, 2, '', 3] 
Output: [1, 2, 3] 
Explanation: 
The falsy values 0, false, and "" are removed from the array, leaving  [1, 2, 3]. 

'''

n=int(input("Enter the size of array: "))
a=[]
falsy=['false',"0","","null"]
b=[]
print("Enter the elements of array:")
for i in range(n):
    num=(input())
    a=a+[num]
for j in range(n):
    if a[j] in falsy:
        continue
    else:
        b=b+[a[j]]
print(b)