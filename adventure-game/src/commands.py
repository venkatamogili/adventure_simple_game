def move_player(direction, current_location):
    # Logic to move the player in the specified direction
    if direction in current_location.exits:
        new_location = current_location.exits[direction]
        return new_location
    else:
        return current_location

def interact_with_object(object_name, current_location):
    # Logic to interact with an object in the current location
    if object_name in current_location.objects:
        return f"You interact with the {object_name}."
    else:
        return f"There is no {object_name} here."

def complete_quest(quest_name, player):
    # Logic to complete a quest
    if quest_name in player.quests:
        player.quests[quest_name].complete()
        return f"You have completed the quest: {quest_name}!"
    else:
        return f"You have not started the quest: {quest_name}."

def show_inventory(player):
    # Logic to display the player's inventory
    if player.inventory:
        return "Your inventory contains: " + ", ".join(player.inventory)
    else:
        return "Your inventory is empty."