"""
This module defines the Hollow abstract class and its subclasses, SpookyHollow and MysticalHollow, representing
treasure locations in a maze. SpookyHollows contain unique treasures while MysticalHollows share treasures
across multiple locations. Each class provides methods to organize treasures and retrieve the best value-to-weight
treasure based on backpack capacity.
"""
from __future__ import annotations
__author__ = "Nashmia Shakeel"
"""
Ensure you have read the introduction and task 1 and understand what 
is prohibited in this task.
This includes:
The ban on inbuilt sort methods .sort() or sorted() in this task.
And ensure your treasure data structure is not banned.

"""
from abc import ABC, abstractmethod
from typing import List
from copy import deepcopy
from config import Tiles
from treasure import Treasure, generate_treasures
from data_structures.heap import MaxHeap
from data_structures.bst import BinarySearchTree
from betterbst import BetterBST

class Hollow(ABC):
    """
    DO NOT MODIFY THIS CLASS
    Mystical troves of treasure that can be found in the maze
    There are two types of hollows that can be found in the maze:
    - Spooky Hollows: Each of these hollows contains unique treasures that can be found nowhere else in the maze.
    - Mystical Hollows: These hollows contain a random assortment of treasures like the spooky hollow however all mystical hollows are connected, so if you remove a treasure from one mystical hollow, it will be removed from all other mystical hollows.
    """

    # DO NOT MODIFY THIS ABSTRACT CLASS
    """
    Initialises the treasures in this hollow
    """

    def __init__(self) -> None:
        self.treasures = self.gen_treasures()
        self.restructure_hollow()

    @staticmethod
    def gen_treasures() -> List[Treasure]:
        """
        This is done here, so we can replace it later on in the auto marker.
        This method contains the logic to generate treasures for the hollows.

        Returns:
            List[Treasure]: A list of treasures that can be found in the maze
        """
        return generate_treasures()

    @abstractmethod
    def restructure_hollow(self):
        pass

    @abstractmethod
    def get_optimal_treasure(self, backpack_capacity: int) -> Treasure | None:
        pass

    def __len__(self) -> int:
        """
        After the restructure_hollow method is called, the treasures attribute should be updated
        don't create an additional attribute to store the number of treasures in the hollow.
        """
        return len(self.treasures)


class SpookyHollow(Hollow):

    def restructure_hollow(self) -> None:
        """
        Re-arranges the treasures in the hollow from a list to a new
        data structure that is better suited for the get_optimal_treasure method.

        The new treasures data structure can't be an ArrayR or list variant (LinkedList, python list, sorted list, ...).
        No lists! Breaching this will count as a major error and lose up to 100% of the marks of the task!

        Returns:
            None - This method should update the treasures attribute of the hollow

        Complexity:
            (This is the actual complexity of your code,
            remember to define all variables used.)
            Best Case Complexity: O(n log n)
            Worst Case Complexity: O(n log n)
            Where n is the number of treasures in the hollow

        Complexity requirements for full marks:
            Best Case Complexity: O(n log n)
            Worst Case Complexity: O(n log n)
            Where n is the number of treasures in the hollow

        Analysis:
            This method iterates through each treasure in the self.treasures list and calculates the
            value-to-weight ratio for each treasure leading to a complexity of O(n)
            After calculating the ratios, the method inserts each (ratio, treasure) pair into the BetterBST. Inserting each item into
            the BST has a complexity of O(log n) per insertion. Therefore, inserting n treasures
            results in a total time complexity of O(n log n). Hence the overall complexity for
            this method is o(n(log(n)) for both best and worst case.
        """
        treasures_spooky = self.treasures
        temp_list = []
        for i in treasures_spooky:
            divide = i.value / i.weight
            temp_list.append((divide,i))
        self.treasures = BetterBST(temp_list)

    def get_optimal_treasure(self, backpack_capacity: int) -> Treasure | None:
        """
        Removes the ideal treasure from the hollow
        Takes the treasure which has the greatest value / weight ratio
        that is less than or equal to the backpack_capacity of the player as
        we can't carry treasures that are heavier than our backpack capacity.

        Ensure there are only changes to the treasures contained in the hollow
        if there is a viable treasure to take. If there is a viable treasure
        only remove that treasure from the hollow, no other treasures should be removed.

        Returns:
            Treasure - the ideal treasure that the player should take.
            None - if all treasures are heavier than the backpack_capacity
            or the hollow is empty

        Complexity:
            (This is the actual complexity of your code,
            remember to define all variables used.)
            Best Case Complexity: O(log(n))
            Worst Case Complexity: O(n)
            n is the number of treasures in the hollow

        Complexity requirements for full marks:
            Best Case Complexity: O(log(n))
            Worst Case Complexity: O(n)
            n is the number of treasures in the hollow

        Analysis:
            In order to find the optimal treasure from the BST tree we would we have to iterate
            through the tree  hence for the best case the first treasure that we extract is the
            optimal treasure meeting the requirement hence we exit the loop early and simply delete the treasure which has complexity of
            O(log(n)) as the depth of the tree is log(n) because the tree is balanced hence leading to a overall
            complexity of o(log(n))
            However if the treasure does not meet the requirement then we would have to iterate through all the treasures
            in the tree in order to find the one that meets the requirement leading to a complexity of O(n)
            hence the overall complexity of worst case is O(n) if we have traversed through all the treasures in the tree
         """

        valid_treasure = None

        for present_key in self.treasures:
            ratio_s = present_key.key
            treasure_taken = present_key.item
            if treasure_taken.weight <= backpack_capacity:
                valid_treasure = treasure_taken

        if valid_treasure:
            del self.treasures[ratio_s]
            return valid_treasure
        else:
            return None

    def __str__(self) -> str:
        return Tiles.SPOOKY_HOLLOW.value

    def __repr__(self) -> str:
        return str(self)


class MysticalHollow(Hollow):

    def restructure_hollow(self) -> None:
        """
        Re-arranges the treasures in the hollow from a list to a new
        data structure that is better suited for the get_optimal_treasure method.

        The new treasures data structure can't be an ArrayR or list variant (LinkedList, python list, sorted list, ...).
        No lists! Breaching this will count as a major error and lose up to 100% of the marks of the task!

        Returns:
            None - This method should update the treasures attribute of the hollow

        Complexity:
            (This is the actual complexity of your code,
            remember to define all variables used.)
            Best Case Complexity: O(n)
            Worst Case Complexity: O(n)
            Where n is the number of treasures in the hollow

        Complexity requirements for full marks:
            Best Case Complexity: O(n)
            Worst Case Complexity: O(n)
            Where n is the number of treasures in the hollow

        Analysis:
            This method iterates through each treasure in the self.treasures list and calculates the
            value-to-weight ratio for each treasure leading to a complexity of O(n)
            After this it constructs a max-heap using heapify() which has the complexity of O(n)
            Hence the complexity for both best and worst case is O(n)

        # """
        self.treasures_mystical = self.treasures
        new_treasures = []
        for j in self.treasures_mystical:
            divide_m = j.value / j.weight
            new_treasures.append((divide_m,j))
        self.treasures = MaxHeap.heapify(new_treasures)


    def get_optimal_treasure(self, backpack_capacity: int) -> Treasure | None:
        """
        Removes the ideal treasure from the hollow
        Takes the treasure which has the greatest value / weight ratio
        that is less than or equal to the backpack_capacity of the player as
        we can't carry treasures that are heavier than our backpack capacity.

        Ensure there are only changes to the treasures contained in the hollow
        if there is a viable treasure to take. If there is a viable treasure
        only remove that treasure from the hollow, no other treasures should be removed.

        Returns:
            Treasure - the ideal treasure that the player should take.
            None - if all treasures are heavier than the backpack_capacity
            or the hollow is empty

        Complexity:
            (This is the actual complexity of your code,
            remember to define all variables used.)
            Best Case Complexity: O(log n)
            Worst Case Complexity: O(n log n)
            Where n is the number of treasures in the hollow

        Complexity requirements for full marks:
            Best Case Complexity: O(log n)
            Worst Case Complexity: O(n log n)
            Where n is the number of treasures in the hollow

        Analysis:
            The maximum treasure is retrieved using get_max() which has the complexity of O(logn) and if
            this treasure's weight is less than equal to backpack capacity then it directly returns this treasure
            hence this is the best case complexity of O(log(n)) as it doesn't have to traverse through the rest of the treasures
            however if treasure does not meet the requirement then we have to keep extracting treasures from the heap
            and storing them temporarily hence we would traverse through all the treasures in the heap and then heapify the heap which maintains the heap structure and has a complexity of o(n)
            leading to a total of O(n*log(n))
        """

        temp_treasures = []
        while len(self.treasures) != 0:
            ratio_m, treasure_taken_m = self.treasures.get_max()
            if treasure_taken_m.weight <= backpack_capacity:
                return treasure_taken_m
            else:
                temp_treasures.append((ratio_m, treasure_taken_m))
        self.treasures = MaxHeap.heapify(temp_treasures)
        return None


    def __str__(self) -> str:
            return Tiles.MYSTICAL_HOLLOW.value

    def __repr__(self) -> str:
        return str(self)

