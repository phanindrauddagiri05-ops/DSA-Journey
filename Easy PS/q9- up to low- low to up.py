'''
Testcase1 : JohnWick  
Output : jOHNwICK  
Explanation : All the upper case letters changed to lower case and vise  versa.  
Testcase1 : Korean  
Output : kOREAN  
Explanation : All the upper case letters changed to lower case and vise  versa.  

'''

str=input("Enter a string:")
nstr=''
for i in str:
    
    a=ord(i)
    if a>=65 and a<=90:
        nstr=nstr+(chr(a+32))
    else:
        nstr=nstr+(chr(a-32))
print(nstr)


'or'

"""
str1=input("Enter a string:")
nstr1=''
for i in str1:
    
    
    if ord(i)>=ord('A') and ord(i)<=ord('Z'):
        nstr1=nstr1+chr(ord(i)+32)
    else:
        nstr1=nstr1+chr(ord(i)-32)
print(nstr1)"""