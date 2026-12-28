'''
* * * * *
* *   * * 
*   *   * 
* *   * * 
* * * * * 

'''

n=int(input("Enter size of pattern:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==n or j==1 or j==n or i==1 or i==j or i==(n+1)-j:
            print("*",end=" ")
        else:
            print("  ",end="")
    print()