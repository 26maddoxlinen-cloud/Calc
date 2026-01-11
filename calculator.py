print("Hi, I am a calculator. Please type two numbers.")
var1 = float(input())
var2 = float(input())

print("Do you want to add, subtract, divide, multiply or long divide these numbers?")
ans = input()

if ans == "add":
  print(var1 + var2)

if ans == "subtract":
  print(var1 - var2)

if ans == "divide":
  print(var1 / var2)

if ans == "multiply":
  print(var1 * var2)

if ans == "long divide":
  print(var1 % var2)