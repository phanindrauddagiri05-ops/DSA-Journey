'''
Convert String to Title Case
Question: Write a function that converts a string to title case (capitalize the first letter of each word).
Testcase: "hello world"
Output: "Hello World"
Explanation: The first letter of each word is capitalized, resulting in "Hello World".

'''

str=input("Enter a string: ")
nstr=''
c=0
for i in str:
    c+=1
for i in range(c):
    if i==0 or str[i-1]==' ':
        nstr=nstr+chr(ord(str[i])-32)
    else:
        nstr=nstr+str[i]

print(nstr)