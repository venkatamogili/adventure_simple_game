def start_game():
    print("Welcome to the Adventure Game!")
    print("Your journey begins now...")
    game_loop()

def game_loop():
    while True:
        command = input("Enter a command (type 'help' for options): ")
        process_command(command)

def process_command(command):
    if command == "help":
        show_help()
    elif command == "quit":
        print("Thanks for playing!")
        exit()
    else:
        print("Unknown command. Type 'help' for a list of commands.")

def show_help():
    print("Available commands:")
    print(" - help: Show this help message")
    print(" - quit: Exit the game")
    # Add more commands as the game develops

if __name__ == "__main__":
    start_game()