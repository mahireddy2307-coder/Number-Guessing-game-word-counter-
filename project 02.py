import random

# 1. Number Guessing Game
def number_guessing_game():
    print("\n--- Number Guessing Game ---")

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = int(input("Guess a number between 1 and 100: "))
        attempts += 1

        if guess == secret_number:
            print("Congratulations! You guessed correctly.")
            print("Total attempts:", attempts)
            break
        elif guess < secret_number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")


# 2. Word Counter
def word_counter():
    print("\n--- Word Counter ---")

    filename = "sample.txt"

    try:
        with open(filename, "r") as file:
            content = file.read()
            words = content.split()

            print("Total words:", len(words))

    except FileNotFoundError:
        print("File not found!")


# Main Menu
while True:
    print("\n===== PROJECT 02 =====")
    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        number_guessing_game()
    elif choice == "2":
        word_counter()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")