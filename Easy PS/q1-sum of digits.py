#Write a program to print the sum of the digits in the number.  
#Testcase1 : 101  
#Output : 2  
i="1"
while i=="1":
    a=int(input("Enter a value:"))
    sum=0
    while a>0:
        sum=sum+(a%10)
        a=a//10
    print(sum)
    i=input("Enter 1 to continue.... ")
