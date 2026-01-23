import random

wins = 0
loses = 0

while wins + loses < 1000000001:
 winningdoor = random.randint(1,3)
 choice = random.randint(1,3)


 revealdoor = random.randint(1,3)
 while revealdoor == winningdoor or revealdoor == choice:
    revealdoor = random.randint(1,3)

 contestfinal = random.randint(1,3)
 while contestfinal == choice or contestfinal == revealdoor:
    contestfinal = random.randint(1,3)


 if contestfinal == winningdoor:
    wins = wins + 1
 else:
    loses = loses + 1

winspercent = wins / 10000000

print(winspercent)