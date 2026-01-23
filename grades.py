print("Letter grade here")
numbergrade = input()
numbergrade = int(numbergrade)
lettergrade = "F"

if numbergrade > 89:
    lettergrade = "A" 
elif numbergrade > 79:
    lettergrade = "B"
elif numbergrade > 69:
    lettergrade = "C" 
elif numbergrade > 59:
    lettergrade = "D" 

print(lettergrade)