import random

print("==============================")
print("     NUMBER GUESSING GAME")
print("==============================")

score = 0

while True:
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    print("\nGuess a number between 1 and 100.")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess == secret_number:
                print("Congratulations! Correct guess!")
                points = (max_attempts - attempts + 1) * 10
                score += points
                print("Points earned:", points)
                break

            elif guess < secret_number:
                print("Too low! Try again.")

            else:
                print("Too high! Try again.")

            print("Attempts left:", max_attempts - attempts)

        except ValueError:
            print("Please enter a valid number.")

    else:
        print("Game over!")
        print("Correct number:", secret_number)

    print("Total score:", score)

    play_again = input("Play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Final score:", score)
        print("Thank you for playing!")
        break