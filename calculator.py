operation=input("input a desired operation(+,-,*,/): ")
if operation not in('+','-','*','/'):
    print("invalid operation!")
    exit()

numb1=float(input("input the first number: "))
numb2=float(input("input the second number: "))

print("the process looks like this:",numb1,operation,numb2 )
if operation=='+':
    print(numb1+numb2)
elif operation=='-':
    print(numb1-numb2)
elif operation=='*':
    print(numb1*numb2)
elif operation=='/':
    print(numb1/numb2)



