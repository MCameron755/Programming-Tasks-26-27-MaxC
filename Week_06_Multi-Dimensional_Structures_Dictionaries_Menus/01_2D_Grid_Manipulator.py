"""
TASK: 01 2D Grid Manipulator

# Create an NxM grid resolver - https://bk2coady.medium.com/daily-coding-problem-62-bfe0e398247b
- Initialises a grid filled with zeros
- Allows user to "paint" coordinates
- Displays updated grid each time

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

class GridResolver:
    def __init__(self, rows: int, cols: int):
        self.rows = rows
        self.cols = cols
        self.grid = [[0 for _ in range(cols)] for _ in range(rows)]
        self.display()

    def display(self):
        for row in self.grid:
            print(" ".join(map(str, row)))
        print("-" * (self.cols * 2 - 1))

    def paint(self, row: int, col: int, value: int = 1):
        if 0 <= row < self.rows and 0 <= col < self.cols:
            self.grid[row][col] = value
            self.display()
        else:
            print(f"Coordinates ({row}, {col}) are out of bounds.")

if __name__ == "__main__":
    print("Initial Grid: ")
    resolver = GridResolver(rows=4, cols=5)
