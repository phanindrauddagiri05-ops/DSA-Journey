#Write a program to print reverse of the given number.  
#Testcase1 : 721  
#Output : 127  
#Explanation : Reverse of the number 721 is 127.
n=int(input("Enter a value:"))
num=n
a=0
while n>0:
    a=a*10+(n%10)
    n=n//10
print(f"Reverse of {num} in {a}")