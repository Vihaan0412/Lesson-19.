import random
playing = True
num=str(random.randint(0,9))
print('I will generate a number from 0-9 and you have to guess the one digit number once at a time.')
print('The game ends when you get one hero!')
while playing:
    guess = input('Give me your best guess!/n'"Enter your Guess:")
    
    if num == guess:
        print("You won!!")
        print("The number was", num)
        break
    else:
        print("Your guess is wrong!!, TRY AGAIN")
                  