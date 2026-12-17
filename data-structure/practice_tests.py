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

import unittest
from collections import Counter
import heapq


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


# ============================================================
# TESTS: at least four test cases for every exercise
# Run this file with: python practice_tests.py
# ============================================================

class TestExercise01Duplicates(unittest.TestCase):
    def test_example(self):
        self.assertEqual(find_duplicates([4, 7, 1, 4, 9, 7, 3, 4]), [4, 7])

    def test_no_duplicates(self):
        self.assertEqual(find_duplicates([1, 2, 3, 4]), [])

    def test_duplicate_zero_and_negative(self):
        self.assertEqual(find_duplicates([0, -1, 0, -1, -1]), [0, -1])

    def test_preserves_second_seen_order(self):
        self.assertEqual(find_duplicates([5, 2, 5, 2, 3, 3]), [5, 2, 3])


class TestExercise02TwoSum(unittest.TestCase):
    def test_example_one(self):
        self.assertEqual(two_sum([2, 7, 11, 15], 9), (0, 1))

    def test_example_two(self):
        self.assertEqual(two_sum([3, 2, 4], 6), (1, 2))

    def test_negative_numbers(self):
        self.assertEqual(two_sum([-3, 4, 3, 90], 0), (0, 2))

    def test_same_value_at_different_indexes(self):
        self.assertEqual(two_sum([3, 3], 6), (0, 1))


class TestExercise03GroupAnagrams(unittest.TestCase):
    def test_example(self):
        self.assertEqual(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]),
                         [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]])

    def test_empty_input(self):
        self.assertEqual(group_anagrams([]), [])

    def test_single_word(self):
        self.assertEqual(group_anagrams(["python"]), [["python"]])

    def test_repeated_words(self):
        self.assertEqual(group_anagrams(["ab", "ba", "ab", "abc"]),
                         [["ab", "ba", "ab"], ["abc"]])


class TestExercise04BalancedBrackets(unittest.TestCase):
    def test_nested_valid(self):
        self.assertTrue(is_balanced("{[()()]}"))

    def test_wrong_order(self):
        self.assertFalse(is_balanced("([)]"))

    def test_unclosed_opening(self):
        self.assertFalse(is_balanced("(("))

    def test_empty_and_non_bracket_text(self):
        self.assertTrue(is_balanced(""))
        self.assertTrue(is_balanced("hello (world)"))


class TestExercise05QueueTwoStacks(unittest.TestCase):
    def test_fifo_example(self):
        q = QueueTwoStacks()
        q.enqueue(1); q.enqueue(2); q.enqueue(3)
        self.assertEqual(q.dequeue(), 1)
        q.enqueue(4)
        self.assertEqual([q.dequeue(), q.dequeue(), q.dequeue()], [2, 3, 4])

    def test_single_item(self):
        q = QueueTwoStacks()
        q.enqueue("only")
        self.assertEqual(q.dequeue(), "only")

    def test_empty_dequeue_raises(self):
        q = QueueTwoStacks()
        with self.assertRaises(IndexError):
            q.dequeue()

    def test_interleaved_operations(self):
        q = QueueTwoStacks()
        q.enqueue("a"); q.enqueue("b")
        self.assertEqual(q.dequeue(), "a")
        q.enqueue("c")
        self.assertEqual(q.dequeue(), "b")
        self.assertEqual(q.dequeue(), "c")


class TestExercise06SlidingWindow(unittest.TestCase):
    def test_example(self):
        self.assertEqual(max_sum_window([2, 1, 5, 1, 3, 2], 3), (9, [5, 1, 3]))

    def test_window_is_entire_list(self):
        self.assertEqual(max_sum_window([1, 2, 3], 3), (6, [1, 2, 3]))

    def test_negative_values(self):
        self.assertEqual(max_sum_window([-5, -2, -3, -1], 2), (-3, [-2, -1]))

    def test_tie_returns_first_window(self):
        self.assertEqual(max_sum_window([2, 1, 2, 1], 2), (3, [2, 1]))


class TestExercise07LongestUniqueSubstring(unittest.TestCase):
    def test_example_one(self):
        self.assertEqual(longest_unique_substring("abcabcbb"), (3, "abc"))

    def test_example_two(self):
        self.assertEqual(longest_unique_substring("pwwkew"), (3, "wke"))

    def test_all_unique(self):
        self.assertEqual(longest_unique_substring("python"), (6, "python"))

    def test_empty_and_repeated(self):
        self.assertEqual(longest_unique_substring(""), (0, ""))
        self.assertEqual(longest_unique_substring("aaaa"), (1, "a"))


class TestExercise08PairSumSorted(unittest.TestCase):
    def test_example(self):
        self.assertEqual(pair_sum_sorted([1, 3, 4, 6, 8, 11], 10), (4, 6))

    def test_pair_at_ends(self):
        self.assertEqual(pair_sum_sorted([-2, 0, 3, 8], 6), (-2, 8))

    def test_no_pair(self):
        self.assertIsNone(pair_sum_sorted([1, 2, 3], 20))

    def test_duplicates_can_make_pair(self):
        self.assertEqual(pair_sum_sorted([1, 2, 2, 4], 4), (2, 2))


class TestExercise09LinkedList(unittest.TestCase):
    def test_append_and_string(self):
        ll = LinkedList()
        for n in [10, 20, 30]:
            ll.append(n)
        self.assertEqual(str(ll), "10 -> 20 -> 30 -> None")

    def test_length(self):
        ll = LinkedList()
        self.assertEqual(len(ll), 0)
        ll.append(5); ll.append(6)
        self.assertEqual(len(ll), 2)

    def test_iteration(self):
        ll = LinkedList()
        for n in [1, 2, 3]:
            ll.append(n)
        self.assertEqual(list(ll), [1, 2, 3])

    def test_one_item(self):
        ll = LinkedList()
        ll.append("x")
        self.assertEqual(str(ll), "x -> None")
        self.assertEqual(list(ll), ["x"])


class TestExercise10ReverseLinkedList(unittest.TestCase):
    def test_reverse_multiple_nodes(self):
        ll = LinkedList()
        for n in [10, 20, 30, 40]:
            ll.append(n)
        ll.reverse()
        self.assertEqual(list(ll), [40, 30, 20, 10])

    def test_head_and_tail_after_reverse(self):
        ll = LinkedList()
        for n in [1, 2, 3]:
            ll.append(n)
        ll.reverse()
        self.assertEqual(ll.head.value, 3)
        self.assertEqual(ll.tail.value, 1)

    def test_reverse_one_node(self):
        ll = LinkedList()
        ll.append(7)
        ll.reverse()
        self.assertEqual(list(ll), [7])

    def test_reverse_empty_list(self):
        ll = LinkedList()
        ll.reverse()
        self.assertEqual(list(ll), [])
        self.assertEqual(len(ll), 0)


class TestExercise11MiddleNode(unittest.TestCase):
    def test_odd_length(self):
        ll = LinkedList()
        for n in [1, 2, 3, 4, 5]:
            ll.append(n)
        self.assertEqual(ll.middle_node().value, 3)

    def test_even_length_returns_second_middle(self):
        ll = LinkedList()
        for n in [1, 2, 3, 4, 5, 6]:
            ll.append(n)
        self.assertEqual(ll.middle_node().value, 4)

    def test_single_node(self):
        ll = LinkedList()
        ll.append(99)
        self.assertEqual(ll.middle_node().value, 99)

    def test_empty_list(self):
        ll = LinkedList()
        self.assertIsNone(ll.middle_node())


class TestExercise12CycleDetection(unittest.TestCase):
    def test_no_cycle(self):
        ll = LinkedList()
        for n in [1, 2, 3, 4]:
            ll.append(n)
        self.assertFalse(ll.has_cycle())

    def test_tail_points_to_middle(self):
        ll = LinkedList()
        for n in [1, 2, 3, 4]:
            ll.append(n)
        ll.tail.next = ll.head.next
        self.assertTrue(ll.has_cycle())

    def test_tail_points_to_head(self):
        ll = LinkedList()
        for n in [1, 2, 3]:
            ll.append(n)
        ll.tail.next = ll.head
        self.assertTrue(ll.has_cycle())

    def test_empty_and_single_node(self):
        empty = LinkedList()
        one = LinkedList()
        one.append(1)
        self.assertFalse(empty.has_cycle())
        self.assertFalse(one.has_cycle())


def sample_tree():
    #        1
    #      /   \
    #     2     3
    #    / \     \
    #   4   5     6
    return TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)),
                    TreeNode(3, None, TreeNode(6)))


class TestExercise13TreeTraversals(unittest.TestCase):
    def test_preorder(self):
        self.assertEqual(preorder(sample_tree()), [1, 2, 4, 5, 3, 6])

    def test_inorder(self):
        self.assertEqual(inorder(sample_tree()), [4, 2, 5, 1, 3, 6])

    def test_postorder(self):
        self.assertEqual(postorder(sample_tree()), [4, 5, 2, 6, 3, 1])

    def test_empty_tree(self):
        self.assertEqual(preorder(None), [])
        self.assertEqual(inorder(None), [])
        self.assertEqual(postorder(None), [])


class TestExercise14LevelOrder(unittest.TestCase):
    def test_example_tree(self):
        self.assertEqual(level_order(sample_tree()), [[1], [2, 3], [4, 5, 6]])

    def test_empty_tree(self):
        self.assertEqual(level_order(None), [])

    def test_single_node(self):
        self.assertEqual(level_order(TreeNode(8)), [[8]])

    def test_skewed_tree(self):
        root = TreeNode(1, None, TreeNode(2, None, TreeNode(3)))
        self.assertEqual(level_order(root), [[1], [2], [3]])


class TestExercise15TreeHeight(unittest.TestCase):
    def test_balanced_example(self):
        self.assertEqual(tree_height(sample_tree()), 2)

    def test_empty_tree(self):
        self.assertEqual(tree_height(None), -1)

    def test_single_node(self):
        self.assertEqual(tree_height(TreeNode(10)), 0)

    def test_chain(self):
        root = TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(4))))
        self.assertEqual(tree_height(root), 3)


class TestExercise16BST(unittest.TestCase):
    def test_sorted_values(self):
        bst = BinarySearchTree()
        for n in [50, 30, 70, 20, 40, 60, 80]:
            bst.insert(n)
        self.assertEqual(bst.sorted_values(), [20, 30, 40, 50, 60, 70, 80])

    def test_contains_present_and_absent(self):
        bst = BinarySearchTree()
        for n in [10, 5, 15]:
            bst.insert(n)
        self.assertTrue(bst.contains(15))
        self.assertFalse(bst.contains(99))

    def test_duplicate_not_added(self):
        bst = BinarySearchTree()
        bst.insert(4); bst.insert(4)
        self.assertEqual(bst.sorted_values(), [4])

    def test_negative_values(self):
        bst = BinarySearchTree()
        for n in [0, -5, 8, -10]:
            bst.insert(n)
        self.assertEqual(bst.sorted_values(), [-10, -5, 0, 8])


class TestExercise17ValidateBST(unittest.TestCase):
    def test_valid_bst(self):
        root = TreeNode(10, TreeNode(5), TreeNode(15, TreeNode(12), TreeNode(20)))
        self.assertTrue(is_valid_bst(root))

    def test_invalid_deep_value(self):
        # 6 is in the right subtree of 10, so it violates the root bound.
        root = TreeNode(10, TreeNode(5), TreeNode(15, TreeNode(6), TreeNode(20)))
        self.assertFalse(is_valid_bst(root))

    def test_empty_tree(self):
        self.assertTrue(is_valid_bst(None))

    def test_duplicate_is_invalid(self):
        root = TreeNode(10, TreeNode(10), None)
        self.assertFalse(is_valid_bst(root))


class TestExercise18TopKFrequent(unittest.TestCase):
    def test_example_top_two(self):
        words = "the cat and the dog and the bird".split()
        self.assertEqual(top_k_frequent(words, 2), ["the", "and"])

    def test_alphabetical_tie_break(self):
        self.assertEqual(top_k_frequent(["b", "a", "c"], 2), ["a", "b"])

    def test_k_larger_than_unique_words(self):
        self.assertEqual(top_k_frequent(["x", "x", "y"], 10), ["x", "y"])

    def test_zero_k(self):
        self.assertEqual(top_k_frequent(["a", "b"], 0), [])


class TestExercise19MergeKSortedLists(unittest.TestCase):
    def test_example(self):
        data = [[1, 4, 7], [2, 5, 8], [0, 3, 6, 9]]
        self.assertEqual(merge_k_sorted_lists(data), list(range(10)))

    def test_empty_collection(self):
        self.assertEqual(merge_k_sorted_lists([]), [])

    def test_lists_with_empty_inputs(self):
        self.assertEqual(merge_k_sorted_lists([[], [1, 3], [], [2]]), [1, 2, 3])

    def test_negative_and_duplicate_values(self):
        self.assertEqual(merge_k_sorted_lists([[-3, 0, 2], [-2, 0, 5]]),
                         [-3, -2, 0, 0, 2, 5])


class TestExercise20FirstOccurrence(unittest.TestCase):
    def test_example_found(self):
        self.assertEqual(first_occurrence([1, 2, 4, 4, 4, 7, 9], 4), 2)

    def test_example_missing(self):
        self.assertEqual(first_occurrence([1, 2, 4, 4, 4, 7, 9], 5), -1)

    def test_first_element(self):
        self.assertEqual(first_occurrence([2, 2, 3, 4], 2), 0)

    def test_empty_list(self):
        self.assertEqual(first_occurrence([], 1), -1)


class TestExercise21HashMap(unittest.TestCase):
    def test_put_and_get(self):
        hm = HashMap()
        hm.put("apple", 3)
        hm.put("banana", 5)
        self.assertEqual(hm.get("apple"), 3)
        self.assertEqual(hm.get("banana"), 5)

    def test_update_existing_key_does_not_increase_size(self):
        hm = HashMap()
        hm.put("apple", 3)
        hm.put("apple", 7)
        self.assertEqual(hm.get("apple"), 7)
        self.assertEqual(len(hm), 1)

    def test_remove_existing_and_missing(self):
        hm = HashMap()
        hm.put("x", 1)
        self.assertTrue(hm.remove("x"))
        self.assertFalse(hm.remove("missing"))
        self.assertIsNone(hm.get("x"))

    def test_collision_bucket_keeps_both_items(self):
        # A tiny capacity makes collisions likely; implementation must
        # still correctly handle distinct keys sharing a bucket.
        hm = HashMap(capacity=1)
        hm.put("first", 10)
        hm.put("second", 20)
        self.assertEqual(hm.get("first"), 10)
        self.assertEqual(hm.get("second"), 20)
        self.assertEqual(len(hm), 2)


class TestExercise22Trie(unittest.TestCase):
    def test_search_whole_words(self):
        trie = Trie()
        for word in ["app", "apple", "apply", "bat"]:
            trie.insert(word)
        self.assertTrue(trie.search("app"))
        self.assertTrue(trie.search("apple"))
        self.assertFalse(trie.search("appl"))

    def test_starts_with(self):
        trie = Trie()
        trie.insert("apple")
        self.assertTrue(trie.starts_with("appl"))
        self.assertFalse(trie.starts_with("bat"))

    def test_words_with_prefix(self):
        trie = Trie()
        for word in ["app", "apple", "apply", "bat"]:
            trie.insert(word)
        self.assertEqual(trie.words_with_prefix("app"), ["app", "apple", "apply"])

    def test_empty_prefix_returns_all_words(self):
        trie = Trie()
        for word in ["dog", "cat"]:
            trie.insert(word)
        self.assertEqual(trie.words_with_prefix(""), ["cat", "dog"])


class TestExercise23LRUCache(unittest.TestCase):
    def test_example_eviction(self):
        cache = LRUCache(2)
        cache.put(1, "a"); cache.put(2, "b")
        self.assertEqual(cache.get(1), "a")
        cache.put(3, "c")
        self.assertEqual(cache.get(2), -1)
        self.assertEqual(cache.get(3), "c")

    def test_get_moves_key_to_most_recent(self):
        cache = LRUCache(3)
        cache.put("a", 1); cache.put("b", 2); cache.put("c", 3)
        cache.get("a")
        self.assertEqual(cache.keys_oldest_first(), ["b", "c", "a"])

    def test_update_existing_key(self):
        cache = LRUCache(2)
        cache.put(1, "old"); cache.put(1, "new")
        self.assertEqual(cache.get(1), "new")
        self.assertEqual(cache.keys_oldest_first(), [1])

    def test_capacity_one(self):
        cache = LRUCache(1)
        cache.put("a", 1)
        cache.put("b", 2)
        self.assertEqual(cache.get("a"), -1)
        self.assertEqual(cache.get("b"), 2)


class TestExercise24ShortestPathGrid(unittest.TestCase):
    def test_reachable_grid(self):
        grid = ["..#.", ".#..", "...#", "#..."]
        self.assertEqual(shortest_path_grid(grid), 6)

    def test_no_path(self):
        self.assertEqual(shortest_path_grid([".#", "#."]), -1)

    def test_single_open_cell(self):
        self.assertEqual(shortest_path_grid(["."]), 0)

    def test_blocked_start_or_end(self):
        self.assertEqual(shortest_path_grid(["#.", ".."]), -1)
        self.assertEqual(shortest_path_grid(["..", ".#"]), -1)


class TestExercise25CountIslands(unittest.TestCase):
    def test_example(self):
        grid = ["11000", "11000", "00100", "00011"]
        self.assertEqual(count_islands(grid), 3)

    def test_all_water(self):
        self.assertEqual(count_islands(["000", "000"]), 0)

    def test_all_land_is_one_island(self):
        self.assertEqual(count_islands(["111", "111"]), 1)

    def test_diagonal_cells_are_separate(self):
        self.assertEqual(count_islands(["10", "01"]), 2)


class TestExercise26CourseOrder(unittest.TestCase):
    def assert_valid_order(self, prereqs, order):
        self.assertIsNotNone(order)
        self.assertEqual(set(order), set(prereqs))
        self.assertEqual(len(order), len(prereqs))
        positions = {course: i for i, course in enumerate(order)}
        for course, required in prereqs.items():
            for dependency in required:
                self.assertLess(positions[dependency], positions[course])

    def test_example_dependencies(self):
        prereqs = {
            "intro": [],
            "data structures": ["intro"],
            "algorithms": ["data structures"],
            "databases": ["intro"],
            "projects": ["algorithms", "databases"]
        }
        self.assert_valid_order(prereqs, course_order(prereqs))

    def test_empty_courses(self):
        self.assertEqual(course_order({}), [])

    def test_cycle_returns_none(self):
        prereqs = {"a": ["b"], "b": ["a"]}
        self.assertIsNone(course_order(prereqs))

    def test_independent_courses(self):
        prereqs = {"math": [], "python": [], "writing": []}
        self.assert_valid_order(prereqs, course_order(prereqs))


class TestExercise27Dijkstra(unittest.TestCase):
    def test_example(self):
        graph = {
            "A": [("B", 4), ("C", 1)],
            "B": [("D", 1)],
            "C": [("B", 2), ("D", 5)],
            "D": [("E", 3)],
            "E": []
        }
        self.assertEqual(dijkstra(graph, "A"),
                         {"A": 0, "B": 3, "C": 1, "D": 4, "E": 7})

    def test_unreachable_node(self):
        graph = {"A": [("B", 2)], "B": [], "C": []}
        result = dijkstra(graph, "A")
        self.assertEqual(result["B"], 2)
        self.assertEqual(result["C"], float("inf"))

    def test_zero_weight_edge(self):
        graph = {"A": [("B", 0)], "B": [("C", 2)], "C": []}
        self.assertEqual(dijkstra(graph, "A"), {"A": 0, "B": 0, "C": 2})

    def test_start_node(self):
        graph = {"start": [], "other": []}
        result = dijkstra(graph, "start")
        self.assertEqual(result["start"], 0)
        self.assertEqual(result["other"], float("inf"))


class TestExercise28MergeSort(unittest.TestCase):
    def test_example(self):
        self.assertEqual(merge_sort([38, 27, 43, 3, 9, 82, 10]),
                         [3, 9, 10, 27, 38, 43, 82])

    def test_empty_and_single(self):
        self.assertEqual(merge_sort([]), [])
        self.assertEqual(merge_sort([5]), [5])

    def test_duplicates_and_negative_values(self):
        self.assertEqual(merge_sort([3, -1, 3, 0, -5]), [-5, -1, 0, 3, 3])

    def test_stability(self):
        records = [("ana", 90), ("ben", 85), ("cy", 90), ("dee", 85)]
        result = merge_sort(records)
        self.assertEqual(result, [("ben", 85), ("dee", 85),
                                  ("ana", 90), ("cy", 90)])


class TestExercise29MinimumCoins(unittest.TestCase):
    def test_dp_example(self):
        self.assertEqual(min_coins([1, 3, 4], 6), 2)

    def test_impossible_amount(self):
        self.assertEqual(min_coins([2, 4], 7), -1)

    def test_zero_amount(self):
        self.assertEqual(min_coins([1, 3, 4], 0), 0)

    def test_greedy_can_be_worse(self):
        coins = [1, 3, 4]
        self.assertEqual(min_coins(coins, 6), 2)
        self.assertEqual(greedy_coin_count(coins, 6), 3)


class TestExercise30Permutations(unittest.TestCase):
    def test_three_items(self):
        result = generate_permutations([1, 2, 3])
        expected = {
            (1, 2, 3), (1, 3, 2), (2, 1, 3),
            (2, 3, 1), (3, 1, 2), (3, 2, 1)
        }
        self.assertEqual({tuple(p) for p in result}, expected)

    def test_two_items(self):
        result = generate_permutations(["a", "b"])
        self.assertEqual({tuple(p) for p in result}, {("a", "b"), ("b", "a")})

    def test_one_item(self):
        self.assertEqual(generate_permutations([9]), [[9]])

    def test_empty_list(self):
        self.assertEqual(generate_permutations([]), [[]])


if __name__ == "__main__":
    unittest.main(verbosity=2)
