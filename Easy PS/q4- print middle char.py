'''

Write a program to print middle character(s) in the given string or 
number.  
Testcase1 : Wonder  
Output : nd  
Explanation : The middle characters in the given word Wonder is nd.  
Testcase1 : World  
Output : r  
Explanation : The middle character in the given word World is r.  Test Case 1 : 6969  
Output : 96  
Explanation : The middle character in the given number 6969 is 96.  

'''

str=input("Enter a string:")
c=0
for i in str:
    c+=1
if(c%2==0):
    
        a=c//2
        print(str[a-1:a+1])
else:
    b=c//2
    print(str[b])