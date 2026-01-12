class Location:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.items = []
        self.connections = {}

    def add_item(self, item):
        self.items.append(item)

    def connect(self, direction, location):
        self.connections[direction] = location

    def get_details(self):
        details = f"{self.name}\n{self.description}\n"
        if self.items:
            details += "You see: " + ", ".join(self.items) + "\n"
        if self.connections:
            details += "Paths lead to: " + ", ".join(self.connections.keys()) + "\n"
        return details


class GameWorld:
    def __init__(self):
        self.locations = {}
        self.create_world()

    def create_world(self):
        forest = Location("Forest", "A dark and spooky forest.")
        cave = Location("Cave", "A damp cave with echoes.")
        village = Location("Village", "A small village with friendly faces.")

        forest.connect("north", cave)
        cave.connect("south", forest)
        cave.connect("east", village)
        village.connect("west", cave)

        self.locations = {
            "forest": forest,
            "cave": cave,
            "village": village
        }

    def get_location(self, name):
        return self.locations.get(name.lower())

    def get_world_details(self):
        return "\n".join(location.get_details() for location in self.locations.values())