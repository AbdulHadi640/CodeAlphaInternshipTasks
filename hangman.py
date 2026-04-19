import random

words=['camel','dog','cat','monkey','tiger','lion','giraffe','elephant','zebra','bear']

print("Welcome To hangman Game  you have to guess name of Animal!")
no_of_tries=6
guessed_word=[]
correct_word=random.choice(words)
print(correct_word)
user_correct_guessed=""
for i in correct_word:
    user_correct_guessed+='_'
print(user_correct_guessed)

while no_of_tries:
    user_correct_guessed=""
    guess=input("Guess the Letter ")
    for i in correct_word:
        if i in guessed_word:
            user_correct_guessed += i

        elif guess == i :
            user_correct_guessed += guess
            if guess not in guessed_word:
                guessed_word.append(guess)
        else:
            user_correct_guessed+="_"
    if guess not in correct_word:
        no_of_tries-=1
        print(f"You have {no_of_tries}  tries left")

    print(user_correct_guessed)
    if user_correct_guessed == correct_word:
        print("You Won")
        break
    if user_correct_guessed!=guessed_word and no_of_tries<=0:
        print("You lost")

