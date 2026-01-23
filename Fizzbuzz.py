num = 0
while num < 101: 
    print("\n")
    num = num + 1
    if num % 3 and num % 5 == 0:
        print("Fizzbuzz")
    elif num % 3 == 0:
            print("fizz")
    elif num % 5 == 0:
        print("buzz")
    else: 
        print (num) 