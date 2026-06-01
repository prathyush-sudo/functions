# Simple calculator program
def add(P,Q):
    return P+Q
def sub(P,Q):
    return P-Q
def multiply(P,Q):
    return P*Q
def div(P,Q):
    return P/Q
print("a. add \nb.sub \nc.multiply\nd.div")
choice=input("enter your choice: ")
num1=int(input("enter first number: "))
num2=int(input("enter second number: "))
if choice == 'a':
    print("the sum is: ",add(num1,num2))
elif choice == 'b':
    print("the difference is: ",sub(num1,num2)) 
elif choice == 'c':
    print("the product is: ",multiply(num1,num2))
elif choice == 'd':    
    print("the quotient is: ",div(num1,num2))
else:    
    print("invalid choice")

