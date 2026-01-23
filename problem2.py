def isprime(var1):
 if var1 < 2: return False 
 for i in range (2, int(var1**.5) + 1):
    if var1 % i == 0:
      return False
 return True    
def biggestprime(digits):
  begin = 10**digits - 1
  finish = 10**(digits - 1)
  for var2 in range(begin, finish - 1, -1):
    if isprime(var2):
      return var2
  return None

number = int(input("how many digits would you like?"))
print(f"result: {biggestprime(number)}")