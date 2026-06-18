import random
#greet the player
print('Welcome to the word-guessing game!')
name = input('Enter your name: ')
print(f'Goodluck! , {name}')
words = ["apple", "beach", "chair", "dance", "eagle",
          "flame", "grape", "house", "juice", "knife",
          "lemon", "mount", "niece", "ocean", "piano",
            "queen", "river", "stone", "tiger", "unity"]
word = random.choice(words)
guesses = ''
attempts=0
#getting the number of lives from the player
lives = int(input('enter the number of lives: '))
while lives <=0:
    print('thats invalid number of lives bro, it cant be negative or zero, try again')
    lives = int(input('enter the number of lives: '))
#main game logic
while lives > 0:
    won = True
    for char in word:
        if char in guesses:
            print(char, end=' ')
        else:
            print('_', end=' ')
            won=False
    print()
    if won == True:
        print(f'\nyou have won the game!, within {attempts} tries, CONGRATS {name}!')
        break

#getting the guessfrom the player
    guess=input('\nenter a character: ').lower()
#verifying the guess
    if len(guess) != 1:
        print('\nenter only ONE character:')
        continue
    elif guess in guesses:
        print('\nyou already guess this character before')
        continue
#saving incorrect guess
    elif guess not in word:
        attempts +=1
        lives-=1
        guesses+=guess
        print('\nHAHA, you guessed it WRONG >:D')
        print(f'you have {lives} lives left, use those WISELY ')
        continue
#saving the correct guess
    elif guess in word:
        print('\nYES, that character is in the word!')
        attempts+=1
        guesses += guess
        continue
else:
    print(f'GAME OVER!, you are out of lives, the word was {word}, better luck next time {name}!')