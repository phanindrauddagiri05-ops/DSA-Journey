'''
● Reverse an Array 
Problem: Write a function to reverse the elements in an array. 
Testcase 1: 
Input: [1, 2, 3, 4, 5] 
Output: [5, 4, 3, 2, 1] 
Explanation: 
The array [1, 2, 3, 4, 5] is reversed to [5, 4, 3, 2, 1].

'''
n=int(input("Enter the size of array: "))
a=[]
b=[]
print("Enter the elements of array:")
for i in range(n):
    num=int(input())
    a=a+[num]
    b=[num]+b
print(f"Original array is: {a}x\nReversed array is: {b}")