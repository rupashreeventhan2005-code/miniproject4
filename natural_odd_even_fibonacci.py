def natural_number(n):
    print("natural number:")
    for i in range (1,n+1):
        print(i,end=" ")
    print()

def even_number(n):
    print("even number:")
    for i in range (1,n+1):
        if i%2==0:
            print(i,end=" ")
    print()

def odd_number(n):
    print("odd number:")
    for i in range (1,n+1):
        if i%2!=0:
            print(i,end=" ")
    print()

def fibonacci(n):
    print("Fibonacci series:")
    a,b=0,1
    for i in range(n):
        print(a,end=" ")
        a,b= b,a+b
    print()

print("1.Natural number")
print("2.even number")
print("3.odd number")
print("4.Fibonacci Series")

choice=int(input("Enter the choice:"))
limit=int(input("Enter the limit:"))

if choice==1:
    natural_number(limit)
elif choice==2:
    even_number(limit)
elif choice==3:
    odd_number(limit)
elif choice==4:
    fibonacci(limit)
else:
    print("Invalid choice")






