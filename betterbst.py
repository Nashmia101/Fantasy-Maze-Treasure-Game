"""
This module provides the BetterBST class which is a subclass of BinarySearchTree, which builds a balanced
BST from a list of (key, item) pairs. By sorting and inserting elements in a balanced way, BetterBST
ensures efficient search, insert, and delete operations.
"""

from __future__ import annotations
__author__ = "Nashmia Shakeel"
from typing import List, Tuple, TypeVar
from data_structures.bst import BinarySearchTree
from algorithms.mergesort import mergesort
K = TypeVar('K')
I = TypeVar('I')


class BetterBST(BinarySearchTree[K, I]):
    def __init__(self, elements: List[Tuple[K, I]]) -> None:
        """
        Initialiser for the BetterBST class.
        We assume that the all the elements that will be inserted
        into the tree are contained within the elements list.

        As such you can assume the length of elements to be non-zero.
        The elements list will contain tuples of key, item pairs.

        First sort the elements list and then build a balanced tree from the sorted elements
        using the corresponding methods below.

        Args:
            elements(List[tuple[K, I]]): The elements to be inserted into the tree.

        Complexity:
            Best Case Complexity: O(n * log(n))
            Worst Case Complexity: O(n * log(n))
            where n is the number of elements in the input.

        Analysis:
        The overall complexity of BST is O(n*log(n)) as two methods are required to take place in order to
        construct this BST which lead to this complexity those methods are sorting elements and building the tree
        The complexity for __sort_elements is O(n*log(n))
        The complexity for build_balanced_tree is O(n*log(n))
        Hence when we add these two complexities together we get O(n * log(n)) which is the complexity of BST for both
        best and worst case.
        """
        super().__init__()
        new_elements: List[Tuple[K, I]] = self.__sort_elements(elements)
        self.__build_balanced_tree(new_elements)

    def __sort_elements(self, elements: List[Tuple[K, I]]) -> List[Tuple[K, I]]:
        """
        Recall one of the drawbacks to using a binary search tree is that it can become unbalanced.
        If we know the elements ahead of time, we can sort them and then build a balanced tree.
        This will help us maintain the O(log n) complexity for searching, inserting, and deleting elements.

        Args:
            elements (List[Tuple[K, I]]): The elements we wish to sort.

        Returns:
            list(Tuple[K, I]]) - elements after being sorted.

        Complexity:
           Best Case Complexity: O(n * log(n))
           Worst Case Complexity: O(n * log(n))
           where n is the number of elements in the list.

        Analysis:
            This method makes use of mergesort in order to sort the elements and mergesort has the
            time complexity of o(n * log(n)) for both worst and best case hence the overall complexity for this
            method is O(n * log(n))
        """
        sorted_nums = mergesort(elements)
        return sorted_nums


    def __build_balanced_tree(self, elements: List[Tuple[K, I]]) -> None:
        """
        This method will build a balanced binary search tree from the sorted elements.

        Args:
            elements (List[Tuple[K, I]]): The elements we wish to use to build our balanced tree.

        Returns:
            None

        Complexity:
            (This is the actual complexity of your code, 
            remember to define all variables used.)
            Best Case Complexity: O(n * log(n))
            Worst Case Complexity: O(n * log(n))
            where n is the number of elements in the list.

        Justification:
            The method recursively divides the sorted list into 2 sections right and left
            and finds the middle number of that particular section
            hence this is O(1) complexity
            Then each element from the list is inserted into the tree leading to O(n) insertions.
            This will help us create a balanced tree with depth of log(n) which will lead to
            an overall complexity of O(n*log(n))

        Complexity requirements for full marks:
            Best Case Complexity: O(n * log(n))
            Worst Case Complexity: O(n * log(n))
            where n is the number of elements in the list.
        """
        if len(elements) == 0:
            return None
        else:
            m =((len(elements))//2)
            key, value = elements[m]
            self[key] = value
            left = elements[0:m]
            right = elements[m+1:]
            self.__build_balanced_tree(left)
            self.__build_balanced_tree(right)
            return None




