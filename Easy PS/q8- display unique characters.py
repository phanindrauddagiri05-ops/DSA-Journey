'''
Write a program to print the string after removing the duplicate characters  in the string.  
Testcase1 : madam  
Output : d  
Explanation : In the given string madam, the duplicates are m,a. After  removing m’s and a’s from the given string we formed a new string d.  
Testcase1 : donkey  
Output : donkey  
Explanation : In the given string there is no duplicate character.  
'''

str=input("Enter a string:")
emp=''
for i in str:
    c=0
    for j in str:
        if i==j:
            c+=1
    if c==1:
        emp+=i
print(emp)