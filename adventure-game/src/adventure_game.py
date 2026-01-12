import sys

def get_choice(prompt, options):
    print(prompt)
    for i, opt in enumerate(options, 1):
        print(f"  {i}. {opt}")
    while True:
        choice = input("> ").strip().lower()
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(options):
                return idx
        else:
            for i, opt in enumerate(options):
                if choice == opt.lower() or choice == opt.split()[0].lower():
                    return i
        print("Please choose a valid option (number or first word).")

def forest_path(name):
    print(f"\n{name}, you push into the dense forest. The trees block the sun and sounds echo.")
    idx = get_choice("You hear a faint sound ahead. What do you do?", [
        "Follow the sound carefully",
        "Climb a tall tree to scout the area"
    ])
    if idx == 0:
        print("\nYou follow the sound and walk into a trap of tangled vines. You can't free yourself.")
        return "lose"
    else:
        print("\nFrom the treetop you spot an old ruined temple where the map's X might be.")
        idx2 = get_choice("Do you head straight to the temple or circle around and gather supplies?", [
            "Head straight to the temple",
            "Gather supplies from a nearby campsite"
        ])
        if idx2 == 0:
            print("\nAt the temple entrance a collapsed floor gives way — but you find a secret stair leading down.")
            print("Careful steps reward you: in the dim chamber you discover the legendary treasure!")
            return "win"
        else:
            print("\nWhile gathering supplies you are startled by bandits and forced to flee empty-handed.")
            return "lose"

def cave_path(name):
    print(f"\n{name}, you enter the mysterious cave. Cold air and dripping water greet you.")
    idx = get_choice("Inside you see two tunnels. Which do you take?", [
        "Light a torch and take the well-worn tunnel",
        "Proceed through the narrow unlit crevice"
    ])
    if idx == 1:
        print("\nThe crevice collapses behind you. In the dark you slip and twist your ankle badly.")
        return "lose"
    else:
        print("\nWith the torch you navigate the tunnel and find a chamber with a sealed chest.")
        idx2 = get_choice("The chest has a simple lock and a strange symbol. What now?", [
            "Try to pick the lock",
            "Search the chamber for a clue"
        ])
        if idx2 == 0:
            print("\nThe lock snaps and releases a hidden gas — you lose consciousness.")
            return "lose"
        else:
            print("\nBehind a stone you find a carved key matching the symbol. The chest opens to reveal the treasure!")
            return "win"

def start_game():
    print("\nYour quest is to find the legendary treasure hidden in this ancient land.")
    name = input("Adventurer, what is your name? ").strip() or "Explorer"
    print(f"\nWelcome, {name}. Your journey begins now.")
    idx = get_choice("You arrive at a fork in the road. Which path will you take?", [
        "Enter the dark forest",
        "Explore the mysterious cave"
    ])
    if idx == 0:
        return forest_path(name)
    else:
        return cave_path(name)

def play_again():
    idx = get_choice("\nWould you like to play again?", ["Yes", "No"])
    return idx == 0

def main():
    print("Welcome to the Adventure Game!")
    print("In this game, you will explore a mysterious world filled with challenges and quests.")
    try:
        while True:
            result = start_game()
            if result == "win":
                print("\nCongratulations! You found the legendary treasure and completed your quest.")
            else:
                print("\nYour adventure ends here. Better luck next time.")
            if not play_again():
                print("\nThanks for playing. Farewell, adventurer!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\n\nGame aborted. Goodbye.")
        sys.exit(0)

if __name__ == "__main__":
    main()