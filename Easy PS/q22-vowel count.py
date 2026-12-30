'''
Count Vowels in a String
Question: Write a function to count the number of vowels in a given string.
Testcase: "hello world"
Output: 3
Explanation: The vowels in "hello world" are 'e', 'o', and 'o'. Thus, the total count of vowels is 3.

'''
str=input("Enter a string:")
c=0
for i in str:
    if i in 'AEIOUaeiou':
        c+=1
print(c)