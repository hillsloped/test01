import random

print("Welcome to Hillsloped Command Script! Run /help for all commands. Run /quit to close :)")

while True:
    command = input("Enter command: ")

    if command == "/dice":
        print(random.randint(1, 6))

    elif command == "/calculate":
        num1 = float(input("First number: "))
        operation = input("Operation (+, -): ")
        num2 = float(input("Second number: "))

        if operation == "+":
            print(num1 + num2)
        elif operation == "-":
            print(num1 - num2)
        else:
            print("Unsupported operation. Use + or -.")

    elif command == "/test":
        print("Ran print successfully.")

    elif command == "/help":
        print("Commands: /dice, /calculate, /test, /help, /coinflip, /password, /quit")

    elif command == "/coinflip":
        coin = ["Heads", "Tails"]
        print(random.choice(coin))

    elif command == "/password":
        amount = int(input("How many characters? "))
        characters = (
            "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            "abcdefghijklmnopqrstuvwxyz"
            "0123456789"
            "~?><.,:;\"'{[}]()&*!@#$%^+-=\\_"
        )

        for _ in range(amount):
            print(random.choice(characters), end="")
        print()

    elif command == "/r":
        print("Ran print successfully.")
    
    
    elif command == "/quit":
        break

    else:
        print("Unknown command!")
