OPERATORS_SUPPORTED = ("+", "-", "*", "/", "~")

def calculate(text_input):
  for operator in OPERATORS_SUPPORTED:
    if operator in text_input:
      num1, num2 = map(int, text_input.split(operator))
      break

  if operator == "+":
    return num1 + num2
  
  elif operator  == "-":
    return num1 - num2

  elif operator == "*" :
    return num1 * num2
  
  elif operator == "/" :
    return num1 / num2

  elif operator == "~" :
    print(f"The remainder is {num1 % num2}")
    return num1 // num2
  



print("Welcome to the Python calculator!")
number_of_calculation = int(input("How many calculations do you want to do?"))
for _ in range(number_of_calculation):
  user_input = input("What do you want to calculate? ")
  result = calculate(user_input)
  print(f"The answer is {result}")
  
  
   
    