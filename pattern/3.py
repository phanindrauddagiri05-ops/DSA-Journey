'''
* * * * * 
* * * * 
* * * 
* * 
* 

'''

n=int(input("Enter size of pattern:"))
for i in range(n,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()
