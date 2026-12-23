import random

number = random.randint(1, 100)
attempts = 0

print("1 nunchi 100 lopala oka number guess chey!")

while True:
    guess = int(input("Nee guess: "))
    attempts = attempts + 1

    if guess < number:
        print("Inka pedda number try chey")
    elif guess > number:
        print("Inka chinna number try chey")
    else:
        print("Correct! Number", number)
        print("Nuvvu", attempts, "attempts lo guess chesavu")
        break
