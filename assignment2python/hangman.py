import random

def play_hangman():

    words = ["python", "software", "alpha", "coding", "logic"]

    stages = [
        "-----\n|   |\n|\n|\n|\n|",
        "-----\n|   |\n|   O\n|\n|\n|",
        "-----\n|   |\n|   O\n|   |\n|\n|",
        "-----\n|   |\n|   O\n|  /|\n|\n|",
        "-----\n|   |\n|   O\n|  /|\\\n|\n|",
        "-----\n|   |\n|   O\n|  /|\\\n|  /\n|",
        "-----\n|   |\n|   O\n|  /|\\\n|  / \\\n|"
    ]

    word = random.choice(words)
    guessed = []
    wrong = 0

    print("\n===== HANGMAN GAME =====")

    while wrong < 6:
        display = ""

        for ch in word:
            if ch in guessed:
                display += ch + " "
            else:
                display += "_ "

        print("\nWord:", display)
        print(stages[wrong])
        print("Remaining Attempts:", 6 - wrong)
        print("Guessed Letters:", " ".join(guessed))

        if "_" not in display:
            print("\nYou Won! Word:", word)
            return

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input")
            continue

        if guess in guessed:
            print("Already guessed")
            continue

        guessed.append(guess)

        if guess not in word:
            wrong += 1
            print("Wrong guess")
        else:
            print("Correct guess")

    print("\nGame Over. Word was:", word)


if __name__ == "__main__":
    play_hangman()