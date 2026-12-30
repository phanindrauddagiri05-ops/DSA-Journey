'''
String-Based Questions
Reverse a String : 
Question: Write a function to reverse a given string.
Testcase: "hello"
Output: "olleh"
Explanation: The reverse of the string "hello" is "olleh". Each character's order is reversed.

'''

str=input("Enter a string:")
rev=''
for i in str:
    rev=i+rev
print(rev)