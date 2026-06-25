import random
print("Welcome to the Number guessing Game!")
number=random.randint(1,100)
def difficulty():
    level=input("Type easy or hard:")
    if level=="easy":
        print("You have 10 attempts remaining to guess the number")
        for i in range(9,-1,-1):
            guess=int(input("Make a guess:"))
            if guess>number:
                print("Too high.")
                print("Guess again")
                print(f"You have {i} attempts remaining to guess the number")
            elif guess<number:
                print("Too low.")
                print("Guess again")
                print(f"You have {i} attempts remaining to guess the number")
            elif guess==number:
                print(f"You got it!The answer is {number}")
                return
            if i==0:
                print("you're lost")
    if level=="hard":
        print("You have 5 attempts remaining to guess the number")
        for i in range(4,-1,-1):
            guess=int(input("Make a guess:"))
            if guess>number:
                print("Too high.")
                print("Guess again")
                print(f"You have {i} attempts remaining to guess the number")
            elif guess<number:
                print("Too low.")
                print("Guess again")
                print(f"You have {i} attempts remaining to guess the number")
            elif guess==number:
                print(f"You got it!The answer is {number}")
                return
            if i==0:
                print("you're lost")

difficulty()
