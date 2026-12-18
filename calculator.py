num1=int(input("enter first number:"))
num2=int(input("enter second number:"))
operator=input("select an oprator(+,-,*,/)")
if operator == "+":
	answer = num1 + num2
	print(answer)
elif operator == "-":
	answer = num1 - num2
	print(answer)
elif operator == "*":
	answer = num1 * num2
	print(answer)
elif operator == "/":
	answer = num1 / num2
	print(answer)
else:
	raise ValueError("Invalid operator")