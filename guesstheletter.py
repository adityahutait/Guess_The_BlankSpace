import random

word_list = ["jjk", "hxh", "aot", "op"]
word = random.choice(word_list)
#win = 0
#lose = 0

hidden = ["_"] * len(word)
print(" ".join(hidden))

guess_l = set()

lives = len(word)
run = True

while run:
    print("lives: ", lives)
    if lives > 0  and "_" in hidden:
        guess = input("enter a letter to find: ").lower()

        if guess.isdigit():
            print("no.s not allowed!")
            continue

        guess_l.add(guess)

        if guess in word:
            print("letter Found")
            for i in range(len(word)):
                if word[i] == guess:
                    hidden[i] = guess
                    print(" ".join(hidden))
        else:
            print("Incorrect!  Try Again.")
            lives -= 1
    else:
        print("you win!")
        run = False

print("Game over")