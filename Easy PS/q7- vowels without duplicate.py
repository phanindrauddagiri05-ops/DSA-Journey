'''
• Write a program to print the vowels in the given string and repeated  vowel should be printed only single time.  
Testcase1 : Helloworld  
Output : eo  
Explanation : Vowels in the given string Helloworld are e,o,o . The  single vowels among them are eo .  

'''

str=input("Enter a string:")
c=0
rev=''
nrev=''
for i in str:
    if i in "aeiouAEIOU":
        rev=rev+i
        if i not in nrev:
                nrev=nrev+i
print(f"The vowels of '{str}' is '{nrev}'")