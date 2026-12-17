import random 
playing = True
number = str(random.randint(0, 9))

print ("Guess the number from 0 to 9.")
print("Win by guessing right!")

while playing:
    guess = input("Your guess: ")
    if number == guess:
        print("You win!")
        print("The number was", number)
        break
    else: 
        print("Wrong, try again.")