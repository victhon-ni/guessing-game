import random
print("number gueesing game")
print("guess the number between 1 to 50")

number=random.randint(1 , 50)
attempts=0
while True:
    guess=int(input("enter your guess:"))
    attempts+=1

    if guess>number:
        print("too high")
    elif guess<number:
        print("too low")
    else:
        print("correct guess!")
        print("attempts:",attempts)
        break

    