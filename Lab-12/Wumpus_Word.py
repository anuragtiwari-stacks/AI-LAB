import random

SIZE = 4

class WumpusWorld:
    def __init__(self):
        self.grid = [["" for _ in range(SIZE)] for _ in range(SIZE)]
        self.agent = (0, 0)
        self.place_objects()

    def place_objects(self):
        positions = [(i, j) for i in range(SIZE) for j in range(SIZE)]
        positions.remove((0, 0))  # agent start safe

        self.wumpus = random.choice(positions)
        positions.remove(self.wumpus)

        self.gold = random.choice(positions)
        positions.remove(self.gold)

        self.pits = random.sample(positions, 3)

    def adjacent(self, x, y):
        dirs = [(1,0),(-1,0),(0,1),(0,-1)]
        adj = []
        for dx, dy in dirs:
            nx, ny = x + dx, y + dy
            if 0 <= nx < SIZE and 0 <= ny < SIZE:
                adj.append((nx, ny))
        return adj

    def percepts(self, pos):
        x, y = pos
        percept_list = []

        if pos == self.gold:
            percept_list.append("Glitter detected!")

        for cell in self.adjacent(x, y):
            if cell == self.wumpus:
                percept_list.append("Stench detected!")
            if cell in self.pits:
                percept_list.append("Breeze detected!")

        if not percept_list:
            percept_list.append("No Breeze, No Stench")

        return percept_list

    def move(self, direction):
        x, y = self.agent

        if direction == "up":
            x -= 1
        elif direction == "down":
            x += 1
        elif direction == "left":
            y -= 1
        elif direction == "right":
            y += 1

        if 0 <= x < SIZE and 0 <= y < SIZE:
            self.agent = (x, y)
        else:
            print("Invalid Move!")

    def check_status(self):
        if self.agent == self.wumpus:
            return "Agent encountered the Wumpus! Game Over."
        if self.agent in self.pits:
            return "Agent fell into a Pit! Game Over."
        if self.agent == self.gold:
            return "Agent found the Gold! Success."
        return "Safe"

def play():
    game = WumpusWorld()

    while True:
        print("\nAgent Position:", game.agent)
        print("Percepts:", ", ".join(game.percepts(game.agent)))

        status = game.check_status()
        if status != "Safe":
            print(status)
            break

        print("Move Options: up, down, left, right")
        move = input("Agent chooses: ").lower()

        game.move(move)

play()