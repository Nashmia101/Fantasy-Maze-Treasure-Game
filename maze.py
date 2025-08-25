"""
This module defines a maze for games, including positions, walls, and treasure-containing hollows. It helps find treasures and way out of the maze
"""
from __future__ import annotations
__author__ = "Nashmia Shakeel"
from dataclasses import dataclass
from typing import List, Tuple

from config import Directions, Tiles
from hollows import Hollow, MysticalHollow, SpookyHollow
from treasure import Treasure


class Position:
    def __init__(self, row: int, col: int) -> None:
        """
        Args:
            row(int): Row number in this maze cell position
            col(int): Column number in this maze cell position
        """
        self.row: int = row
        self.col: int = col

    def __eq__(self, value: object) -> bool:
        return isinstance(value, Position) and value.row == self.row and value.col == self.col

    def __repr__(self):
        return str(self)

    def __str__(self) -> str:
        return f"({self.row}, {self.col})"


@dataclass
class MazeCell:
    tile: str | Hollow
    position: Position
    visited: bool = False

    def __str__(self) -> str:
        return str(self.tile)

    def __repr__(self) -> str:
        return f"'{self.tile}'"


class Maze:
    directions: dict[Directions, Tuple[int, int]] = {
        Directions.UP: (-1, 0),
        Directions.DOWN: (1, 0),
        Directions.LEFT: (0, -1),
        Directions.RIGHT: (0, 1),
    }

    def __init__(self, start_position: Position, end_positions: List[Position], walls: List[Position], hollows: List[tuple[Hollow, Position]], rows: int, cols: int) -> None:
        """
        Constructs the maze you should never be interacting with this method.
        Please take a look at `load_maze_from_file` & `sample1`

        Args:
            start_position(Position): Starting position in the maze.
            end_positions(List[Position]): End positions in the maze.
            walls(List[Position]): Walls in the maze.
            hollows(List[Position]): Hollows in the maze.
            rows(int): Number of rows in the maze.
            cols(int): Number of columns in the maze.

        Complexity:
            Best Case Complexity: O(_create_grid)
            Worst Case Complexity: O(_create_grid)
        """
        self.start_position: Position = start_position
        self.end_positions: List[Position] = end_positions
        self.rows: int = rows
        self.cols: int = cols
        self.grid: List[List[MazeCell]] = self._create_grid(walls, hollows, end_positions)

    def _create_grid(self, walls: List[Position], hollows: List[(Hollow, Position)], end_positions: List[Position]) -> List[List[MazeCell]]:
        """
        Args:
            walls(List[Position]): Walls in the maze.
            hollows(List[Position]): Hollows in the maze.
            end_positions(List[Position]): End positions in the maze.

        Return:
            List[MazeCell]: The generated maze grid.

        Complexity:
            Best Case Complexity: O(N) where N is the number of cells in the maze.
            Worst Case Complexity: O(N) where N is the number of cells in the maze.
        """
        grid: List[List[MazeCell]] = [[MazeCell(' ', Position(i, j))
                                       for j in range(self.cols)] for i in range(self.rows)]
        grid[self.start_position.row][self.start_position.col] = MazeCell(
            Tiles.START_POSITION.value, self.start_position)
        for wall in walls:
            grid[wall.row][wall.col].tile = Tiles.WALL.value
        for hollow, pos in hollows:
            grid[pos.row][pos.col].tile = hollow
        for end_position in end_positions:
            grid[end_position.row][end_position.col].tile = Tiles.EXIT.value
        return grid

    @staticmethod
    def validate_maze_file(maze_name: str) -> None:
        """
        Mazes must have the following:
        - A start position (P)
        - At least one exit (E)
        - All rows must have the same number of columns
        - Tiles are representations can be found in config.py
        - At least one treasure

        Args:
            maze_name(str): The name of the maze.

        Raises:
            ValueError: If maze_name is invalid.

        Complexity:
            Best Case Complexity: O(N) where N is the number of cells in the maze.
            Worst Case Complexity: O(N) where N is the number of cells in the maze.

            Assuming dictionary operations can be done on O(1) time.
        """
        tile_count: dict[str, int] = {}
        with open(f"./mazes/{maze_name}", 'r') as f:
            lines: List[str] = f.readlines()
            cols: int = len(lines[0].strip())
            for line in lines:
                if len(line.strip()) != cols:
                    raise ValueError(f"Uneven columns in {maze_name} ensure all rows have the same number of columns")
                # Check tiles
                for tile in line.strip():
                    if tile not in tile_count:
                        tile_count[tile] = 1
                    else:
                        tile_count[tile] += 1
        if 'P' not in tile_count or 'E' not in tile_count:
            raise ValueError(f"Missing start or end position in {maze_name}")

        if tile_count['P'] > 1:
            raise ValueError(f"Multiple start positions found in {maze_name}")

        # Check we have at least one treasure
        if not (Tiles.SPOOKY_HOLLOW.value in tile_count or Tiles.MYSTICAL_HOLLOW.value in tile_count):
            raise ValueError(f"No treasures found in {maze_name}")

        valid_types: List[str] = [tile.value for tile in Tiles]
        invalid_tiles: List[str] = [tile for tile in tile_count if tile not in valid_types]
        if invalid_tiles:
            raise ValueError(f"Invalid tile(s) found in {maze_name} ({invalid_tiles})")

    @classmethod
    def load_maze_from_file(cls, maze_name: str) -> Maze:
        """
        Args:
            maze_name(str): The maze name to load the maze from.

        Return:
            Maze: The newly created maze instance.

        Complexity:
            Best Case Complexity: O(N) where N is the number of cells in the maze.
            Worst Case Complexity: O(N) where N is the number of cells in the maze.

            For small mazes we assume the lists we not need to resize.
        """
        cls.validate_maze_file(maze_name)
        end_positions, walls, hollows = [], [], []
        mystical_hollow: MysticalHollow = MysticalHollow()
        start_position: Position | None = None
        with open(f"./mazes/{maze_name}", 'r') as f:
            lines: List[str] = f.readlines()
            rows: int = len(lines)
            cols: int = len(lines[0].strip())
            for i, line in enumerate(lines):
                for j, tile in enumerate(line.strip()):
                    if tile == Tiles.START_POSITION.value:
                        start_position: Position = Position(i, j)
                    elif tile == Tiles.EXIT.value:
                        end_positions.append(Position(i, j))
                    elif tile == Tiles.WALL.value:
                        walls.append(Position(i, j))
                    elif tile == Tiles.SPOOKY_HOLLOW.value:
                        hollows.append((SpookyHollow(), Position(i, j)))
                    elif tile == Tiles.MYSTICAL_HOLLOW.value:
                        hollows.append((mystical_hollow, Position(i, j)))
        assert start_position is not None
        return Maze(start_position, end_positions, walls, hollows, rows, cols)

    def is_valid_position(self, position: Position) -> bool:
        """
        Checks if the position is within the maze and not blocked by a wall.

        Args:
            position (Position): The position to check.

        Returns:
            bool - True if the position is within the maze and not blocked by a wall.

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)

        Analysis:
            This method involves constant checks like comparing row/column boundaries and tile type to see if the position is valid
        """
        if position.row < 0:
            return False
        elif position.row >= self.rows:
            return False
        elif position.col < 0:
            return False
        elif position.col >= self.cols:
            return False
        place = self.grid[position.row][position.col]
        if place.tile == Tiles.WALL.value:
            return False
        else:
            return True


    def get_available_positions(self, current_position: Position) -> List[Position]:
        """
        Returns a list of all the new possible you can move to from your current position.

        Args:
            current_position (Position): Your current position.

        Returns:
            List[Position] - A list of all the new possible you can move to from your current position.

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)

        Analysis:
            This method always checks exactly four fixed directions (UP, DOWN, LEFT, RIGHT), so the number
            of operations does not depend on the input size.
            Each check is done in constant time resulting in O(1) complexity overall for both best and worst case.

        """
        positions_available = []
        for r,c in self.directions.values():
            row_value = current_position.row + r
            col_value = current_position.col + c
            next_position = Position(row_value,col_value)
            validity = self.is_valid_position(next_position)
            if validity == True:
                if self.grid[next_position.row][next_position.col].visited == False:
                    positions_available.append(next_position)
        return positions_available

    def find_way_out(self) -> List[Position] | None:
        """
        Finds a way out of the maze in some cases there may be multiple exits
        or no exits at all.

        Returns:
            List[Position]: If there is a way out of the maze, 
            the path will be made up of the coordinates starting at 
            your original starting point and ending at the exit.

            None: Unable to find a path to the exit, simply return None.

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(n)
            n is the number of positions in the path

        Analysis:
            The depth method which we call in this method runs a Depth first search algorithm in order to find the path of getting out of the maze.
            This algorithm checks each cell to check if it is an exit or not. For the best case the
            first next position is the exit hence without many recursions we will just return the path hence leading to
            a O(1) complexity as it will be a constant time operation.
            However, if it is not an exit then we would have to recursively check each position to find an exit like if the exit is the last
            position in the path hence leading to a O(n) complexity for the worst case
        """
        start: Position = self.start_position
        num_paths = []

        final_way = self.depth(start, self.end_positions, self.grid, num_paths)

        if final_way:
            return num_paths
        else:
            return None

    def depth(self, position: Position, end_positions: List[Position], grid, num_paths: List[Position]) -> bool:

        """
            Recursively goes through maze to find a path to the exit.

            Args:
                position (Position): The current position in the maze.
                end_positions (List[Position]): A list of exit positions in the maze.
                grid: The maze grid containing cells with visited status.
                num_paths (List[Position]): A list that contains the path from the start to the exit.

            Returns:
                bool: Returns True if a path to any exit is found, otherwise returns False.

            Complexity:
                Best Case Complexity: O(1)
                Worst Case Complexity: O(n)
                n is the number of positions in the path

            Analysis:
            In this method we recursively call depth method which carries out a depth first search
            algorithm in order to find the path of getting out of the maze.
            This algorithm checks each position to check if it is an exit or not. For the best case the
            first next position is the exit hence without many recursions we will just return the path hence leading to
            a O(1) complexity as it will be a constant time operation.
            However, if it is not an exit then we would have to recursively check each position to find an exit like if exit is the last
            position in the path hence leading to a O(n) complexity for the worst case

        """

        if position in end_positions:
            num_paths.append(position)
            return True
        else:
            grid[position.row][position.col].visited = True
            num_paths.append(position)
            for i in self.get_available_positions(position):
                way_out = self.depth(i, end_positions, grid, num_paths)
                if way_out:
                    return True
            num_paths.pop()
            return False

    def take_treasures(self, path: List[MazeCell], backpack_capacity: int) -> List[Treasure] | None:
        """
        You must take the treasures in the order they appear in the path selecting treasures
        that have the highest value / weight ratio.
        Remember the total of treasures cannot exceed backpack_capacity, which means
        Individual treasures cannot exceed this value either.

        Should there be no treasures that are viable please return an empty list.

        You do not have to validate the path, it is guaranteed to be a valid path.

        Args:
            path (List[MazeCell]): The path you took to reach the exit.
            backpack_capacity (int): The maximum weight you can carry.

        Returns:
            List[Treasure] - List of the most optimal treasures.
            None - If there are no treasures to take.

        Complexity:
            Best Case Complexity: O(P)
            Worst Case Complexity: O(P * (n *log n))
            n is the number of treasures in the hollow
            P is the number of positions in the path

        Analysis:
          If no hollow is found along the path.Then we will simply iterate over `P` positions in the path, performing constant-time
          checks resulting in O(P) complexity for the best case
          However for the worst case we would iterate through each position in the path which has the complexity of O(P).
          and each position in the path would contain a hollow and the method get_optimal_treasure will be called for each position. In the worst case the optimal treasure
          would be in the last one among the treasures hence we would have to traverse through all the treasures.
          For SpookyHollow worst case will be O(n). Hence, the overall complexity would be O(P * n)
          For MysticalHollow worst case is O(n*log(n)). Hence, the overall complexity would be O(P*(n*log(n))).
          Hence, in the worst case the optimal treasure would be the last treasure in the Mystical Hollow
          so the worst case complexity would be O(P*(n*log(n)))
        """

        treasures_collection = []
        left_capacity = backpack_capacity
        index = 0
        while index < len(path):
            location = path[index]
            found_treasure = None
            if isinstance(location.tile, SpookyHollow):
                found_treasure = location.tile.get_optimal_treasure(left_capacity)

            elif isinstance(location.tile, MysticalHollow):
                found_treasure = location.tile.get_optimal_treasure(left_capacity)

            if found_treasure:
                treasures_collection.append(found_treasure)
                left_capacity = left_capacity - found_treasure.weight

            index = index + 1
        if treasures_collection:
            return treasures_collection
        else:
            return None

    def __repr__(self) -> str:
        return str(self)

    def __str__(self) -> str:
        """
        Returns the grid in a human-readable format.

        Complexity:
        Best Case Complexity: O(n) where n is the number of cells in the maze.
        Worst Case Complexity: O(n) where n is the number of cells in the maze.
        """
        my_grid: str = ""
        for row in self.grid:
            my_grid += "" if my_grid == "" else "\n"
            my_grid += str(row)

        return my_grid


def sample1() -> None:
    maze = Maze.load_maze_from_file("sample.txt")
    print(maze)


def sample2() -> None:
    maze = Maze.load_maze_from_file("sample2.txt")
    print(maze)
    # Samples as to how the grid / maze cells work
    r, c = 4, 0  # row 4, col 0
    print(maze.grid[r][c].position, type(maze.grid[r][c]), f"Visited: {maze.grid[r][c].visited}")
    print(maze.grid[r][c].tile, type(maze.grid[r][c].tile))
    r, c = 2, 3  # row 2, col 3
    print(maze.grid[r][c].position, type(maze.grid[r][c]), f"Visited: {maze.grid[r][c].visited}")
    print(maze.grid[r][c].tile, type(maze.grid[r][c].tile))


if __name__ == "__main__":
    sample1()

