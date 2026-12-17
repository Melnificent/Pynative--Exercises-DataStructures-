"""
DATA STRUCTURES & ALGORITHMS PRACTICE
30 exercises | 4 tests per exercise | 120 tests total

HOW TO USE
1. Work on ONE exercise at a time.
2. Read its docstring and the tests.
3. Replace each `raise NotImplementedError` with your own solution.
4. Run this file:
       python practice_tests.py
5. Tests for unfinished exercises will fail. That is expected.
6. Do not use list.count() or compare every pair for Exercise 1.
7. Read each exercise's requirements carefully, especially time/space complexity.

Only Python's standard library is used.

IMPORTANT API CONTRACTS
- Functions should have the names and parameters shown below.
- LinkedList uses Node(value), with attributes `value` and `next`.
- TreeNode uses attributes `value`, `left`, and `right`.
- For Exercise 9, LinkedList must support append(), __iter__(), __len__(),
  and __str__(). Exercises 10-12 reuse this same LinkedList.
- For Exercise 13 onward, use TreeNode(value, left=None, right=None).
- For Exercise 21, HashMap has put(key, value), get(key), remove(key).
- For Exercise 22, Trie has insert(), search(), starts_with(), words_with_prefix().
- For Exercise 23, LRUCache has get() and put(); `keys_oldest_first()` is
  included as a useful testing method.
"""

# ============================================================
# EXERCISE 1: FIND DUPLICATES IN LINEAR TIME
# Return each duplicated value once, in the order it is first
# encountered for the second time. Target: O(n) average time.
# ============================================================

def find_duplicates(nums):
    raise NotImplementedError


# ============================================================
# EXERCISE 2: TWO SUM WITH A DICTIONARY
# Return a tuple of the two indexes whose values add to target.
# Exactly one answer exists. Do not use an element twice.
# Target: O(n) average time.
# ============================================================

def two_sum(nums, target):
    raise NotImplementedError


# ============================================================
# EXERCISE 3: GROUP ANAGRAMS
# Group anagrams together. Keep groups in the order their first
# word appears, and keep words in their original group order.
# ============================================================

def group_anagrams(words):
    raise NotImplementedError


# ============================================================
# EXERCISE 4: BALANCED BRACKETS WITH A STACK
# Support (), [] and {}. Return True only if brackets are
# correctly matched and nested.
# ============================================================

def is_balanced(text):
    raise NotImplementedError


# ============================================================
# EXERCISE 5: QUEUE USING TWO STACKS
# Implement first-in, first-out behaviour using two Python lists
# as stacks. QueueTwoStacks must have enqueue() and dequeue().
# dequeue() should raise IndexError when the queue is empty.
# ============================================================

class QueueTwoStacks:
    def __init__(self):
        raise NotImplementedError

    def enqueue(self, item):
        raise NotImplementedError

    def dequeue(self):
        raise NotImplementedError


# ============================================================
# EXERCISE 6: MAXIMUM SUM OF K CONSECUTIVE ELEMENTS
# Return (maximum_sum, window_list). If multiple windows tie,
# return the first one. Use a sliding window: O(n) time.
# ============================================================

def max_sum_window(nums, k):
    raise NotImplementedError


# ============================================================
# EXERCISE 7: LONGEST SUBSTRING WITHOUT REPEATING CHARACTERS
# Return (length, substring). If multiple longest substrings
# tie, return the first one. Target: O(n) time.
# ============================================================

def longest_unique_substring(text):
    raise NotImplementedError


# ============================================================
# EXERCISE 8: PAIR WITH TARGET SUM IN A SORTED LIST
# Return the pair of VALUES (not indexes), or None if absent.
# Use two pointers and O(1) extra memory.
# ============================================================

def pair_sum_sorted(nums, target):
    raise NotImplementedError


# ============================================================
# EXERCISE 9: BUILD AND PRINT A LINKED LIST
# Node has `value` and `next`. LinkedList has append(), iteration,
# len(), and string format: "10 -> 20 -> 30 -> None".
# append() should be O(1).
# ============================================================

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        raise NotImplementedError

    def append(self, value):
        raise NotImplementedError

    def __iter__(self):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError

    def __str__(self):
        raise NotImplementedError


# ============================================================
# EXERCISE 10: REVERSE A LINKED LIST
# Add reverse() to LinkedList. Reverse in place by changing
# next references. Return the list or None, but keep head/tail
# correct. The tests inspect the resulting iteration and ends.
# ============================================================

# Add this method to LinkedList:
# def reverse(self):
#     raise NotImplementedError


# ============================================================
# EXERCISE 11: FIND THE MIDDLE NODE
# Add middle_node() to LinkedList. For an even number of nodes,
# return the SECOND middle node. Return the Node, not its value.
# ============================================================

# Add this method to LinkedList:
# def middle_node(self):
#     raise NotImplementedError


# ============================================================
# EXERCISE 12: DETECT A CYCLE IN A LINKED LIST
# Add has_cycle() to LinkedList. Return True if following next
# references eventually revisits a node. Use O(1) extra memory.
# ============================================================

# Add this method to LinkedList:
# def has_cycle(self):
#     raise NotImplementedError


# ============================================================
# EXERCISE 13: BINARY TREE TRAVERSALS
# TreeNode has value, left, right. Return preorder, inorder,
# and postorder traversals as lists.
# ============================================================

class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def preorder(root):
    raise NotImplementedError


def inorder(root):
    raise NotImplementedError


def postorder(root):
    raise NotImplementedError


# ============================================================
# EXERCISE 14: LEVEL-ORDER TRAVERSAL
# Return a list of levels, with each level represented by a list.
# ============================================================

def level_order(root):
    raise NotImplementedError


# ============================================================
# EXERCISE 15: HEIGHT OF A BINARY TREE
# Height is the number of edges on the longest root-to-leaf path.
# Empty tree = -1; one node = 0.
# ============================================================

def tree_height(root):
    raise NotImplementedError


# ============================================================
# EXERCISE 16: BINARY SEARCH TREE
# Implement BST insert(), contains(), and sorted_values().
# Duplicate values should not be inserted.
# ============================================================

class BSTNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        raise NotImplementedError

    def contains(self, value):
        raise NotImplementedError

    def sorted_values(self):
        raise NotImplementedError


# ============================================================
# EXERCISE 17: VALIDATE A BINARY SEARCH TREE
# Every value in a node's left subtree must be smaller, and
# every value in its right subtree must be larger.
# ============================================================

def is_valid_bst(root):
    raise NotImplementedError


# ============================================================
# EXERCISE 18: TOP K FREQUENT WORDS
# Return the k most frequent words. Break ties alphabetically.
# ============================================================

def top_k_frequent(words, k):
    raise NotImplementedError


# ============================================================
# EXERCISE 19: MERGE K SORTED LISTS
# Merge sorted input lists into one sorted list. Implement your
# own heap-based version; do not simply call sorted().
# ============================================================

def merge_k_sorted_lists(lists):
    raise NotImplementedError


# ============================================================
# EXERCISE 20: BINARY SEARCH FOR FIRST OCCURRENCE
# Return the first index of target in sorted nums, or -1.
# Do not use list.index().
# ============================================================

def first_occurrence(nums, target):
    raise NotImplementedError


# ============================================================
# EXERCISE 21: HASH MAP WITH SEPARATE CHAINING
# Use a list of buckets. Each bucket stores (key, value) pairs.
# Implement put(), get(), remove(), and len().
# get() returns None for a missing key; remove() returns bool.
# ============================================================

class HashMap:
    def __init__(self, capacity=8):
        raise NotImplementedError

    def put(self, key, value):
        raise NotImplementedError

    def get(self, key):
        raise NotImplementedError

    def remove(self, key):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError


# ============================================================
# EXERCISE 22: TRIE
# Implement insert(word), search(word), starts_with(prefix),
# and words_with_prefix(prefix). Return matching words in
# alphabetical order from words_with_prefix().
# ============================================================

class Trie:
    def __init__(self):
        raise NotImplementedError

    def insert(self, word):
        raise NotImplementedError

    def search(self, word):
        raise NotImplementedError

    def starts_with(self, prefix):
        raise NotImplementedError

    def words_with_prefix(self, prefix):
        raise NotImplementedError


# ============================================================
# EXERCISE 23: LRU CACHE
# Fixed capacity. get(key) returns value or -1. put() updates
# existing keys and evicts least recently used when full.
# keys_oldest_first() should return keys from oldest to newest.
# Use OrderedDict or an equivalent O(1) design.
# ============================================================

class LRUCache:
    def __init__(self, capacity):
        raise NotImplementedError

    def get(self, key):
        raise NotImplementedError

    def put(self, key, value):
        raise NotImplementedError

    def keys_oldest_first(self):
        raise NotImplementedError


# ============================================================
# EXERCISE 24: SHORTEST PATH IN A GRID (BFS)
# Grid uses "." for open and "#" for blocked. Start at top-left,
# finish at bottom-right. Move up/down/left/right. Count steps.
# Return -1 if no path or either endpoint is blocked.
# ============================================================

def shortest_path_grid(grid):
    raise NotImplementedError


# ============================================================
# EXERCISE 25: COUNT ISLANDS (DFS)
# Grid contains "1" land and "0" water. Land connects only
# horizontally and vertically. Do not mutate the input grid.
# ============================================================

def count_islands(grid):
    raise NotImplementedError


# ============================================================
# EXERCISE 26: COURSE ORDER (TOPOLOGICAL SORT)
# prereqs maps each course to the list of courses that must be
# completed first. Return a valid order, or None if cyclic.
# Every course must appear exactly once.
# ============================================================

def course_order(prereqs):
    raise NotImplementedError


# ============================================================
# EXERCISE 27: DIJKSTRA'S SHORTEST DISTANCES
# graph maps nodes to [(neighbour, non_negative_weight), ...].
# Return distances from start. Unreachable nodes should have
# distance float("inf"). Include all graph keys in the result.
# ============================================================

def dijkstra(graph, start):
    raise NotImplementedError


# ============================================================
# EXERCISE 28: MERGE SORT
# Return a new sorted list. Must be stable. Do not call sorted()
# or list.sort() in your implementation.
# ============================================================

def merge_sort(items):
    raise NotImplementedError


# ============================================================
# EXERCISE 29: MINIMUM COINS (DYNAMIC PROGRAMMING)
# min_coins(coins, amount) returns minimum number of coins, or
# -1 if impossible. greedy_coin_count() repeatedly takes the
# largest possible coin, for comparison with the DP answer.
# ============================================================

def min_coins(coins, amount):
    raise NotImplementedError


def greedy_coin_count(coins, amount):
    raise NotImplementedError


# ============================================================
# EXERCISE 30: GENERATE ALL PERMUTATIONS (BACKTRACKING)
# Return a list of permutations. For this exercise, inputs have
# unique items. The order of permutations does not matter.
# ============================================================

def generate_permutations(items):
    raise NotImplementedError
