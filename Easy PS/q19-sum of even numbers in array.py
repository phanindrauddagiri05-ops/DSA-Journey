'''
● Sum of Even Numbers 
Problem: Write a function that returns the sum of all even numbers in an  array. 
Testcase 1: 
Input: [1, 2, 3, 4, 5] 
Output: 6 
Explanation:
The even numbers in the array are 2 and 4. Their sum is 2  

'''
n=int(input("Enter the size of array:"))
print("Enter the elements of array:")
x=[]
sum=[]
for i in range(n):
    x+=[int(input())]
for j in range(n):
    if x[j]%2==0:
        sum=sum+[x[j]]
print(sum)