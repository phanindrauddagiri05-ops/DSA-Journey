'''
Check if a String is a Palindrome
Question: Write a function to check if a given string is a palindrome.
Testcase: "racecar"
Output: true
Explanation: A palindrome is a string that reads the same forward and backward. Since "racecar" is the same in both directions, the output is true.

'''

str=input("Enter a string:")
rev=''
for i in str:
    rev=i+rev
if str==rev:
    print(True)
else:
    print(False)