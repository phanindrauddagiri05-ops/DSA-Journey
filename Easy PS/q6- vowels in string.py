'''
• Write a program to print the vowels in the given string in reverse order.  
Testcase1 : Helloworld  
Output : ooe  
Explanation : Vowels in the given string Helloworld are e,o,o . The  reverse order of eoo is ooe.  

'''

str=input("Enter a string:")
c=0
rev=''

for i in str:
    if i in "aeiouAEIOU":
        rev=i+rev
print(f"The reverse vowels of '{str}' is '{rev}'")