'''
        * 
      * * *
    * * * * * 
  * * * * * * * 
* * * * * * * * * 

'''
n=int(input("Enter size of row:"))

for i in range(1,n+1):
    print("  "*(n-i),end="")
    for j in range((i+i-1)):
        print("*",end=" ")
    print()