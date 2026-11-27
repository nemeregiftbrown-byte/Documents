secret_number = 7

while True:
    guess = int(input("Enter a number: "))

    if secret_number > guess:
        print("too low")

    elif secret_number < guess:
        print("too high")

    else:
        print("confirmed! win !")
        break
