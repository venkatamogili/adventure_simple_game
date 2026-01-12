def display_welcome_message():
    print("Welcome to the Adventure Game!")
    print("Prepare yourself for an exciting journey.\n")

def get_player_choice(prompt, choices):
    choice = input(prompt).strip().lower()
    while choice not in choices:
        print("Invalid choice. Please try again.")
        choice = input(prompt).strip().lower()
    return choice

def main_menu():
    display_welcome_message()
    choices = ['start', 'quit']
    choice = get_player_choice("What would you like to do? (start/quit): ", choices)
    
    if choice == 'start':
        print("Starting the game...")
        # Here you would call the function to start the game
    elif choice == 'quit':
        print("Thank you for playing! Goodbye!")

if __name__ == "__main__":
    main_menu()