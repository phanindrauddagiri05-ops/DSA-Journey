'''
● Sum of All Elements 
Problem: Write a function that returns the sum of all elements in an array. 
Testcase 1: 
Input: [1, 2, 3, 4] 
Output: 10
Explanation: 
The sum of the elements 1 + 2 + 3 + 4 = 10. 

'''

n=int(input("Enter the size of array:"))
print(f"Enter the {n} elements: ")
a=[]
sum=0

for i in range(n):
    num=int(input())   # we can also use a+=[int(input())] to simplify
    a=a+[num]
    sum+=num

print(f"Sum of elements in array is :{sum}")