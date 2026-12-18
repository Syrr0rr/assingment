class Space:
    """Represents one location in the dungeon"""

    def __init__(self):
        """Initialize the space"""
        self.is_wall = False
        self.objects = []

    def get_symbol(self):
        """Return the symbol representing this space"""
        if self.is_wall:
            return "#"
        return "."

class Dungeon:
    """Represents a grid of spaces."""
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = [[Space() for x in range(width)] for y in range(height)]

    def is_valid_position(self, x, y):
        """Check whether coordinates are inside the dungeon"""
        return 0 <= x < self.width and 0 <= y < self.height

    def get_space(self, x, y):
        """Return the space at the given coordinates"""
        if self.is_valid_position(x, y):
            return self.grid[y][x]
        return None

    def set_wall(self, x, y):
        """Turn a valid space into a wall."""
        space = self.get_space(x, y)
        if space is None:
            return False
        space.is_wall = True
        return True

    def display(self):
        """Display the dungeon using each space's symbol"""
        for row in self.grid:
            for space in row:
                print(space.get_symbol(), end=" ")
            print()

def main():
    """Maain"""
    #Create top/bottem walls
    dungeon = Dungeon(10, 10)
    for x in range(10):
        dungeon.set_wall(x, 0)
        dungeon.set_wall(x, 9)

    # Create walls on left and right
    for y in range(10):
        dungeon.set_wall(0, y)
        dungeon.set_wall(9, y)

    dungeon.set_wall(2, 2)
    dungeon.set_wall(3, 2)
    dungeon.set_wall(5, 3)
    dungeon.set_wall(5, 4)
    dungeon.set_wall(3, 6)
    dungeon.set_wall(4, 6)

    dungeon.display()

    print("\nTesting:")

    print(dungeon.get_space(0, 0).is_wall)
    print(dungeon.get_awspace(-1, 0))
    print(dungeon.get_space(10, 0))
    print(dungeon.set_wall(0, 10))

    small_dungeon = Dungeon(4, 3)
    small_dungeon.set_wall(1, 1)

    print(dungeon.get_space(1, 1).is_wall)
    print(small_dungeon.get_space(1, 1).is_wall)
   
if __name__ == "__main__":
    main()
