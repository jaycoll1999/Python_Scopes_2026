#Local Variable 
a=10   #Global Scope 
b=20   #Global Scope

def numAdd():
    x=20  
    y=30
    sum=a+b
    print(sum)

    Mul=x*y
    print("I am inside the Local Scope")
    print(Mul)
    print(f"The Local Variable x is {x}") #Local Variable x
    print(f"The Local Variable y is {y}") #Local Variable y

numAdd()
print(f"The Global Variable a is {a}")
print(f'The Global Variable b is {b}')

