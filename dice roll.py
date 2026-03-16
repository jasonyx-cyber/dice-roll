import random

while True:
    print("\n🎲 Dice Roller")
    print("1. Roll dice")
    print("2. Quit")

    choice = input("Enter your choice (1-2): ")

    if choice == '2':
        print("Thanks for playing!")
        break

    elif choice == '1':
        num_dice = input("How many dice do you want to roll? ")

        if num_dice.isdigit() and int(num_dice) > 0:
            num_dice = int(num_dice)
            results = []

            for i in range(num_dice):
                roll = random.randint(1, 6)
                results.append(roll)

            print(f"You rolled: {results}")
            print(f"Total: {sum(results)}")

        else:
            print("Please enter a valid number!")

    else:
        print("Invalid choice, try again.")