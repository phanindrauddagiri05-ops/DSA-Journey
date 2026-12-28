'''
● Find the Second Largest Element 
Problem: Write a function to return the second largest number in an array. 
Testcase 1: 
Input: [3, 1, 4, 1, 5, 9] 
Output: 5 
Explanation: 
In the array [3, 1, 4, 1, 5, 9], the second largest number after 9 is 5.

'''
a=[]
n=int(input("Enter the size of array:"))
for i in range(n):
    b=int(input("Enter a value:"))
    a=a+[b]
x=a[0]  #If the array contains only negative numbers (x = 0), your output will incorrectly be 0., so Instead of initializing x = 0, initialize x with the first element of the array.
z=a[0]
for i in a:
    if i>x:
        x=i
    if x==i:
        continue
    elif i>z:
        z=i
        
print(f"First Largest Number in array is: {x}")
print(f"Second Largest Number in array is: {z}")