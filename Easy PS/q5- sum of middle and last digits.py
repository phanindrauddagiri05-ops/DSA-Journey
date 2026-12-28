'''
 Write a program to check whether the digits in-between the first and last  
digit are less than first and last digit, if yes then print true, otherwise print  false.  
Testcase1 : 1672  
Output : false
Explanation : The middle digits 6,7 are not less than first digit 1 and  last digit 7 . 

'''

a=int(input("Enter a number:"))
num=a
c=0

while num>0:
    c=c+1
    num=num//10
fn=0
mn=0
i=1
while a>0:
    if i==1 or i==c:
        fn=fn+(a%10)
    else:
        mn=mn+(a%10)
    i=i+1
    a=a//10
print(fn)
print(mn)
if(fn==mn):
    print("both are equal")
else:
    print("both are different")