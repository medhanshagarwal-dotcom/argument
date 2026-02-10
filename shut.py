import os
x=input("Enter yes or no: ")
if x=='yes':
    print("System is shutting down...")
    os.system("shutdown /s /t 1")
else:
    x=input("Enter yes or no: ")