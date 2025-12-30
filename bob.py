import random
import time

Bank = 100
while Bank >= 5:
    pick = input(f"You have {Bank} dollars. Let's gamble 5 dollars, pick a number 1-8")
    Bank -= 5
    while pick not in "12345678" or len(pick) != 1:
        pick = input("Invalid input... Pick a number 1-8")

    for num in range(50):
        num = random.randint(1,8)
        print(f"The number is... {num}")
        time.sleep(0.05)

    benson = random.randint(1,8)
    print("THE NUMBER IS....")
    time.sleep(1)
    print(f"{benson}!!!!!!!!!")
    if pick == benson:
        print("YOU JUST 10x'ed YOUR FIVE DOLLARS, LET'S GOOOOOOOOO")
        Bank += 50
        print(f"Balance: {Bank}")
    else:
        print("Too bad so sad, thank you for the 5 dollars!")
        print(f"Balance: {Bank}")
print("Buddy bankrupt, LOL!")