import random
from collections import Counter

COLORS = ["R", "G", "B", "Y", "W", "O"]
TRIES = 10
CODE_LENGTH = 4

def generate_code():
    code = []
    for _ in range(CODE_LENGTH):
        color = random.choice(COLORS)  # allows duplicates (typical Mastermind)
        code.append(color)
    return code

def guess_code():
    while True:
        guess = input("Guess (e.g., R G B Y): ").upper().split()
        if len(guess) != CODE_LENGTH:
            print(f"You must guess {CODE_LENGTH} colors.")
            continue
        for color in guess:
            if color not in COLORS:
                print(f"Invalid color: {color}. Valid colors are:", *COLORS)
                break
        else:
            break
    return guess

def check_code(guess, real_code):
    color_counts = Counter(real_code)

    correct_pos = 0
    incorrect_pos = 0
    exact_match = [False] * len(real_code)

    # First pass: exact matches
    for i, (g, r) in enumerate(zip(guess, real_code)):
        if g == r:
            correct_pos += 1
            exact_match[i] = True
            color_counts[g] -= 1

    # Second pass: color-only matches
    for i, g in enumerate(guess):
        if exact_match[i]:
            continue
        if color_counts[g] > 0:
            incorrect_pos += 1
            color_counts[g] -= 1

    return correct_pos, incorrect_pos

def game():
    print(f"Welcome to mastermind, you have {TRIES} tries to guess the code...")
    print("Enter your guess as 4 space-separated letters, e.g. R G B Y")
    print("The valid colors are:", *COLORS)

    code = generate_code()
    for attempts in range(1, TRIES + 1):
        guess = guess_code()
        correct_pos, incorrect_pos = check_code(guess, code)

        if correct_pos == CODE_LENGTH:
            print(f"You guessed the code in {attempts} tries!")
            break

        print(f"Correct Positions: {correct_pos} | Incorrect Positions: {incorrect_pos}")
    else:
        print("You ran out of tries, the code was:", " ".join(code))

if __name__ == "__main__":
    game()
