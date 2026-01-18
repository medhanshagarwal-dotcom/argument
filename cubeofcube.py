def cube(n):
    return n*n*n
n=int(input("Enter a number: "))
def check(n):
    if n%3==0:
        print("Cube of the number is:" , cube(n))
    else:
        print("Sorry, no thanks")
check(n)
        
    