operator = input("Please Enter your operator(+ - * /): ")

num1 = float(input("Please Enter your first number: "))
num2 = float(input("Please Enter your second number: "))


if operator=="+":
    result = num1 + num2
    print(result)
elif operator=="-":
    result = num1 - num2
    print(result)
elif operator=="*":
    result = num1*num2
    print(result)
elif operator=="/":
    result = num1/num2
    print(result)
else:
    print(f"{operator} is not valid")