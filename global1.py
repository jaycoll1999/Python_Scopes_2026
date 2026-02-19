#We change the value of a global 
#global x
#x=x+1
#print(x)

a=10
b=20

def mul():
    x=30
    y=20

    sum=x+y
    print(sum)

    x=x+1
    print(x)

    mul=a*b
    print(mul)

    global a
    a=a+1
    print(a)

mul()   
print(f"The Global Variable s is {a}") 