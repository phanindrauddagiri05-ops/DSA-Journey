'''
Remove Vowels from a String
Question: Write a function to remove all vowels from a given string.
Testcase: "hello world"
Output: "hll wrld"
Explanation: After removing the vowels 'e', 'o', and 'o' from "hello world", we are left with "hll wrld".

'''

str=input("Enter a string:")
nvol=''
for i in str:
    if i in 'AEIOUaeiou':
        continue
    else:
        nvol=nvol+i
print(nvol)