import random
random_number=random.randint(1,10)
while True:
    guess=int(input("enter the guess number between 1-10 : "))
    if guess<random_number :
     print("too low")
    elif guess>random_number :
        print("too high")
    else:
        print("user guesses correctly!")
        break


