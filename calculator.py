
def calculator(num1, operation, num2):
  # using float(num) everywhere because it's getting string input
  if operation == "+":
    return num1 + num2

  elif operation == "-":
    return num1 - num2

  elif operation == "*":
    return num1 * num2

  elif operation == "/":
    if num2 == 0:
      return "Division by zero is not allowed"
    else:
      return num1 / num2

  elif operation == "%":
    return num1 % num2

  elif operation == "**":
    return num1 ** num2

  else:
    return "Invalid operation"

#main execution part
repetations = int(input("How many times you want to perform calculation?"))

for i in range(repetations):
  num1 = input("Enter first number: ")
  operation = input("Enter operation from [+, -, *, /, %, **]: ")
  num2 = input("Enter second number: ")

#find if inputs are convertable to float i.e. numeric
  try:
    num1 = float(num1)
    num2 = float(num2)
  except ValueError:
    print("Invalid input. Please enter numeric values.")
    continue

  if operation in ["+", "-", "*", "/", "%", "**"]:
    print(calculator(float(num1), operation, float(num2)))
    #adding float() above to avoid extra float)() at each no in calculator()
  else:
    print("Invalid input. Please enter input again.")
