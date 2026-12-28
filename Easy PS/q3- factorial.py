'''
Write a program to print factorial of the number.  
Testcase1 : 3  
Output : 6  
Explanation : Factorial of the number 3 is 3*2*1 = 6.  
'''

n=int(input("Enter a number:"))
fact=1
for i in range(1,n+1):
    fact=fact*i
print(f"factorial of {n} is {fact}")