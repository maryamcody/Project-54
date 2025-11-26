def myfunction(n):
    if n <= 0:
        return
    for i in range(0, n+1):
        print("My name is Maryam")
        myfunction(n//2)
        myfunction(n//3)
def myfunction2(n):
    if n <= 0:
        return
    print("Coding is fun ")
    myfunction2(n-1)
myfunction(5)
print("-----")
myfunction2(5)   
