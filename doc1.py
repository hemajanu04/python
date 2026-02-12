import random
import string


# ---------------- NUMBER GUESSING GAME ----------------
def number_guessing_game():
    print("\n🎯 Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"🎉 Congratulations! You guessed it in {attempts} attempts.")
                break
        except ValueError:
            print("Please enter a valid number.")


# ---------------- PASSWORD GENERATOR ----------------
def generate_password():
    try:
        length = int(input("\nEnter password length: "))
        if length < 4:
            print("Password length should be at least 4.")
            return

        lowercase = string.ascii_lowercase
        uppercase = string.ascii_uppercase
        digits = string.digits
        symbols = string.punctuation

        password = [
            random.choice(lowercase),
            random.choice(uppercase),
            random.choice(digits),
            random.choice(symbols)
        ]

        all_characters = lowercase + uppercase + digits + symbols
        password += random.choices(all_characters, k=length - 4)

        random.shuffle(password)

        print("Generated Password:", ''.join(password))

    except ValueError:
        print("Please enter a valid number.")


# ---------------- TO-DO LIST ----------------
def todo_app():
    tasks = []

    while True:
        print("\n==== TO-DO LIST MENU ====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            if not tasks:
                print("No tasks available.")
            else:
                print("\nYour Tasks:")
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task}")

        elif choice == "2":
            task = input("Enter new task: ")
            tasks.append(task)
            print("Task added successfully!")

        elif choice == "3":
            if not tasks:
                print("No tasks to remove.")
            else:
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task}")
                try:
                    task_number = int(input("Enter task number to remove: "))
                    removed = tasks.pop(task_number - 1)
                    print(f"Removed task: {removed}")
                except (ValueError, IndexError):
                    print("Invalid task number.")

        elif choice == "4":
            break
        else:
            print("Invalid choice.")


# ---------------- MAIN MENU ----------------
def main():
    while True:
        print("\n===== MAIN MENU =====")
        print("1. Number Guessing Game")
        print("2. Password Generator")
        print("3. To-Do List App")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            number_guessing_game()
        elif choice == "2":
            generate_password()
        elif choice == "3":
            todo_app()
        elif choice == "4":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
