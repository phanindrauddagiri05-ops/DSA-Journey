'''
Write a program to print all the Upper case letters in the string in reverse  order and then followed by the lower case letters .  
Testcase1 : NumberOne  
Output : ONumberne  
Explanation : In the given string NumberOne, Uppercase letters are N,O.  The reverse order of them are ON next it is followed by lowe case letters  (umberne). So final string is ONumberne.

Testcase1 : ClassLeader  
Output : LClasseader  
Explanation : In the given string ClassLeader, Uppercase letters are C,L.  The reverse order of them are LC next it is followed by lowe case letters  (lasseader). So final string is LClasseader. 

'''

str=input("Enter a string:")
temp=''
for i in str:
    if ord(i)>=65 and ord(i)<=90:
        temp=i+temp
    else:
        temp=temp+i
print(temp)