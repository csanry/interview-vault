# Interview Vault

A comprehensive study vault and reference repository for technical coding interviews, data structures, classical algorithms, and LeetCode problem-solving patterns implemented in Python.

---

## Table of Contents

- [Overview](#overview)
- [Repository Structure](#repository-structure)
- [Data Structures](#data-structures)
  - [Linear Data Structures](#linear-data-structures)
  - [Trees](#trees)
- [Algorithms](#algorithms)
  - [Algorithmic Patterns](#algorithmic-patterns)
  - [Searching Algorithms](#searching-algorithms)
  - [Sorting Algorithms](#sorting-algorithms)
  - [Greedy & Graph Algorithms](#greedy--graph-algorithms)
- [LeetCode Blind 75](#leetcode-blind-75)
- [Workflow & Tooling](#workflow--tooling)
  - [Scaffolding New LeetCode Problems](#scaffolding-new-leetcode-problems)
  - [Code Quality & Formatting](#code-quality--formatting)

---

## Overview

This repository serves as an organized personal vault for mastering technical interviews. It contains:

- **Data Structure Implementations:** Fundamental data structures written from scratch in Python with accompanying unit tests and concept notes.
- **17 Coding Patterns:** Step-by-step breakdowns of essential problem-solving patterns (Sliding Window, Two Pointers, Cyclic Sort, Two Heaps, Tree BFS/DFS, etc.).
- **Classical Algorithms:** Searching, sorting, and greedy/graph pathfinding algorithms.
- **LeetCode Blind 75 Solutions:** Well-tested Python solutions with full problem descriptions, edge cases, time/space complexity analysis, and pytest test suites.
- **Automation Utilities:** Scaffolding scripts to quickly generate boilerplate code, test files, and documentation for new problems.

---

## Repository Structure

```
interview-vault/
├── algorithms/
│   ├── greedy/                     # Greedy algorithm theory and Dijkstra's algorithm
│   ├── patterns/                   # 17 Core algorithmic problem-solving patterns
│   ├── searching/                  # Linear & Binary search notes
│   └── sorting/                    # Bubble, Selection, Insertion, Merge, and Quick Sort
├── leetcode/
│   └── blind75/                    # Blind 75 solutions, test suites, and problem notes
├── linear_data_structures/         # Stacks, Queues, Deques, Linked Lists (theory + code + tests)
├── trees/                          # Binary, BST, AVL, and balanced tree theory and traversals
├── create_new_leetcode.py          # CLI generator for scaffolding new Blind 75 problems
└── Makefile                        # Linting, formatting, testing, and cleanup shortcuts
```

---

## Data Structures

### Linear Data Structures

Detailed notes, Python implementations, and unit test suites located in [`linear_data_structures/`](./linear_data_structures).

| Data Structure | Concept Notes | Implementation | Test Suite |
| :--- | :---: | :---: | :---: |
| **Stack** | [01_stack.md](./linear_data_structures/01_stack.md) | [stack.py](./linear_data_structures/stack.py) | [stack_test.py](./linear_data_structures/stack_test.py) |
| **Queue** | [02_queue.md](./linear_data_structures/02_queue.md) | [queue.py](./linear_data_structures/queue.py) | — |
| **Circular Queue** | [03_circular_queue.md](./linear_data_structures/03_circular_queue.md) | [circular_queue.py](./linear_data_structures/circular_queue.py) | — |
| **Priority Queue** | [04_priority_queue.md](./linear_data_structures/04_priority_queue.md) | — | — |
| **Deque (Double-Ended Queue)** | [05_deque.md](./linear_data_structures/05_deque.md) | [deque.py](./linear_data_structures/deque.py) | — |
| **Linked List** | [06_linked_list.md](./linear_data_structures/06_linked_list.md) | [linked_list.py](./linear_data_structures/linked_list.py) | [linked_list_test.py](./linear_data_structures/linked_list_test.py) |
| **Linked List Operations** | [07_linked_list_operations.md](./linear_data_structures/07_linked_list_operations.md) | [linked_list.py](./linear_data_structures/linked_list.py) | [linked_list_test.py](./linear_data_structures/linked_list_test.py) |

---

### Trees

Tree structure fundamentals, balance properties, and traversals located in [`trees/`](./trees).

| Topic | Notes | Description |
| :--- | :---: | :--- |
| **Tree Overview** | [01_tree.md](./trees/01_tree.md) | Basic tree terminology, properties, and node relationships |
| **Tree Traversals** | [02_tree_traversal.md](./trees/02_tree_traversal.md) | Inorder, Preorder, Postorder (DFS) and Level-order (BFS) |
| **Binary Tree** | [03_binary_tree.md](./trees/03_binary_tree.md) | Binary tree definitions, properties, and applications |
| **Full Binary Tree** | [04_full_binary_tree.md](./trees/04_full_binary_tree.md) | Trees where every node has 0 or 2 children |
| **Perfect Binary Tree** | [05_perfect_binary_tree.md](./trees/05_perfect_binary_tree.md) | Internal nodes have 2 children and all leaves are at the same level |
| **Complete Binary Tree** | [06_complete_binary_tree.md](./trees/06_complete_binary_tree.md) | Levels completely filled except possibly the last, left-aligned |
| **Balanced Binary Tree** | [07_balanced_binary_tree.md](./trees/07_balanced_binary_tree.md) | Height difference between left and right subtrees $\le 1$ |
| **Binary Search Tree** | [08_binary_search_tree.md](./trees/08_binary_search_tree.md) | Ordered binary trees supporting efficient lookup, insertion, deletion |
| **AVL Tree** | [09_avl_tree.md](./trees/09_avl_tree.md) | Self-balancing BST using single and double rotations |

---

## Algorithms

### Algorithmic Patterns

Comprehensive guides and Python implementations for the 17 interview patterns located in [`algorithms/patterns/`](./algorithms/patterns).

| # | Pattern | Documentation | Implemented Problems |
| :-: | :--- | :---: | :---: |
| 01 | **Sliding Window** | [01_sliding_window.md](./algorithms/patterns/01_sliding_window/01_sliding_window.md) | 8 Problems |
| 02 | **Two Pointers** | [02_two_pointers.md](./algorithms/patterns/02_two_pointers/01_two_pointers.md) | 7 Problems |
| 03 | **Fast & Slow Pointers** | [03_fast_and_slow_pointers.md](./algorithms/patterns/03_fast_and_slow_pointers/01_fast_and_slow_pointers.md) | 6 Problems |
| 04 | **Merge Intervals** | [04_merge_intervals.md](./algorithms/patterns/04_merge_intervals/01_merge_intervals.md) | 4 Problems |
| 05 | **Cyclic Sort** | [05_cyclic_sort.md](./algorithms/patterns/05_cyclic_sort/01_cyclic_sort.md) | 5 Problems |
| 06 | **In-place Reversal of a LinkedList** | [06_inplace_reverse_linked_list.md](./algorithms/patterns/06_inplace_reverse_linked_list/01_inplace_reverse_linked_list.md) | 3 Problems |
| 07 | **Tree BFS (Breadth-First Search)** | [07_tree_bfs.md](./algorithms/patterns/07_tree_bfs/01_tree_bfs.md) | 7 Problems |
| 08 | **Tree DFS (Depth-First Search)** | [08_tree_dfs.md](./algorithms/patterns/08_tree_dfs/01_tree_dfs.md) | 2 Problems |
| 09 | **Two Heaps** | [09_two_heaps.md](./algorithms/patterns/09_two_heaps/01_two_heaps.md) | 3 Problems |
| 10 | **Subsets** | [01_subsets.md](./algorithms/patterns/10_subsets/01_subsets.md) | Concept Guide |
| 11 | **Modified Binary Search** | [01_modified_binary_search.md](./algorithms/patterns/11_modified_binary_search/01_modified_binary_search.md) | Concept Guide |
| 12 | **Bitwise XOR** | [01_bitwise_XOR.md](./algorithms/patterns/12_bitwise_XOR/01_bitwise_XOR.md) | Concept Guide |
| 13 | **Top 'K' Elements** | [01_top_k_elements.md](./algorithms/patterns/13_top_k_elements/01_top_k_elements.md) | Concept Guide |
| 14 | **K-way Merge** | [01_k_way_merge.md](./algorithms/patterns/14_k_way_merge/01_k_way_merge.md) | Concept Guide |
| 15 | **0/1 Knapsack (Dynamic Programming)** | [01. 01 Knapsack.md](./algorithms/patterns/15.%2001%20Knapsack%20%28Dynamic%20Programming%29/01.%2001%20Knapsack.md) | Concept Guide |
| 16 | **Topological Sort (Graph)** | [01. Topological sort.md](./algorithms/patterns/16.%20Topological%20sort%20%28Graph%29/01.%20Topological%20sort.md) | Concept Guide |
| 17 | **Miscellaneous** | [01. Misc.md](./algorithms/patterns/17.%20Miscellaneous/01.%20Misc.md) | Concept Guide |

---

### Searching Algorithms

Located in [`algorithms/searching/`](./algorithms/searching).

| Algorithm | Concept Notes | Time Complexity (Avg / Worst) | Space Complexity |
| :--- | :---: | :---: | :---: |
| **Linear Search** | [01_linear_search.md](./algorithms/searching/01_linear_search.md) | $O(n)$ / $O(n)$ | $O(1)$ |
| **Binary Search** | [02_binary_search.md](./algorithms/searching/02_binary_search.md) | $O(\log n)$ / $O(\log n)$ | $O(1)$ |

---

### Sorting Algorithms

Located in [`algorithms/sorting/`](./algorithms/sorting).

| Algorithm | Concept Notes | Time Complexity (Avg / Worst) | Space Complexity | Stable |
| :--- | :---: | :---: | :---: | :---: |
| **Bubble Sort** | [01_bubble_sort.md](./algorithms/sorting/01_bubble_sort.md) | $O(n^2)$ / $O(n^2)$ | $O(1)$ | Yes |
| **Selection Sort** | [02_selection_sort.md](./algorithms/sorting/02_selection_sort.md) | $O(n^2)$ / $O(n^2)$ | $O(1)$ | No |
| **Insertion Sort** | [03_insertion_sort.md](./algorithms/sorting/03_insertion_sort.md) | $O(n^2)$ / $O(n^2)$ | $O(1)$ | Yes |
| **Merge Sort** | [04_merge_sort.md](./algorithms/sorting/04_merge_sort.md) | $O(n \log n)$ / $O(n \log n)$ | $O(n)$ | Yes |
| **Quick Sort** | [05_quick_sort.md](./algorithms/sorting/05_quick_sort.md) | $O(n \log n)$ / $O(n^2)$ | $O(\log n)$ | No |

---

### Greedy & Graph Algorithms

Located in [`algorithms/greedy/`](./algorithms/greedy).

| Topic | Notes | Description |
| :--- | :---: | :--- |
| **Greedy Algorithms** | [01_greedy.md](./algorithms/greedy/01_greedy.md) | Core concepts, greedy choice property, and optimal substructure |
| **Dijkstra's Algorithm** | [02_dijkstra.md](./algorithms/greedy/02_dijkstra.md) | Single-source shortest path algorithm on weighted graphs |

---

## LeetCode Blind 75

Structured solutions, explanations, and pytest suites located in [`leetcode/blind75/`](./leetcode/blind75).

| # | Problem | Category | Problem Notes | Python Solution | Pytest Suite |
| :-: | :--- | :--- | :---: | :---: | :---: |
| 01 | **Two Sum** | Array / Hash Map | [README.md](./leetcode/blind75/01_two_sum/README.md) | [two_sum.py](./leetcode/blind75/01_two_sum/two_sum.py) | [test_two_sum.py](./leetcode/blind75/01_two_sum/test_two_sum.py) |
| 02 | **Best Time to Buy & Sell Stock** | Array / Two Pointers | [README.md](./leetcode/blind75/02_best_time_to_buy_and_sell_a_stock/README.md) | [best_time_to_buy_and_sell.py](./leetcode/blind75/02_best_time_to_buy_and_sell_a_stock/best_time_to_buy_and_sell.py) | [test_best_time_to_buy_and_sell.py](./leetcode/blind75/02_best_time_to_buy_and_sell_a_stock/test_best_time_to_buy_and_sell.py) |
| 03 | **Contains Duplicate** | Array / Hash Set | [README.md](./leetcode/blind75/03_contains_duplicate/README.md) | [contains_duplicate.py](./leetcode/blind75/03_contains_duplicate/contains_duplicate.py) | [test_contains_duplicate.py](./leetcode/blind75/03_contains_duplicate/test_contains_duplicate.py) |
| 04 | **Product of Array Except Self** | Array / Prefix Products | [README.md](./leetcode/blind75/04_product_of_array_except_self/README.md) | [product_of_array_except_self.py](./leetcode/blind75/04_product_of_array_except_self/product_of_array_except_self.py) | [test_product_of_array_except_self.py](./leetcode/blind75/04_product_of_array_except_self/test_product_of_array_except_self.py) |
| 05 | **Maximum Subarray** | Array / Dynamic Programming | [README.md](./leetcode/blind75/05_maximum_subarray/README.md) | [maximum_subarray.py](./leetcode/blind75/05_maximum_subarray/maximum_subarray.py) | [test_maximum_subarray.py](./leetcode/blind75/05_maximum_subarray/test_maximum_subarray.py) |
| 06 | **Maximum Product Subarray** | Array / Dynamic Programming | [README.md](./leetcode/blind75/06_maximum_product_subarray/README.md) | [maximum_product_subarray.py](./leetcode/blind75/06_maximum_product_subarray/maximum_product_subarray.py) | [test_maximum_product_subarray.py](./leetcode/blind75/06_maximum_product_subarray/test_maximum_product_subarray.py) |
| 07 | **Find Minimum in Rotated Sorted Array** | Binary Search | [README.md](./leetcode/blind75/07_find_minimum_in_rotated_sorted_array/README.md) | [find_minimum_in_rotated_sorted_array.py](./leetcode/blind75/07_find_minimum_in_rotated_sorted_array/find_minimum_in_rotated_sorted_array.py) | [test_find_minimum_in_rotated_sorted_array.py](./leetcode/blind75/07_find_minimum_in_rotated_sorted_array/test_find_minimum_in_rotated_sorted_array.py) |
| 08 | **Search in Rotated Sorted Array** | Binary Search | [README.md](./leetcode/blind75/08_search_in_rotated_sorted_array/README.md) | [search_in_rotated_sorted_array.py](./leetcode/blind75/08_search_in_rotated_sorted_array/search_in_rotated_sorted_array.py) | [test_search_in_rotated_sorted_array.py](./leetcode/blind75/08_search_in_rotated_sorted_array/test_search_in_rotated_sorted_array.py) |
| 09 | **Three Sum** | Two Pointers / Sorting | [README.md](./leetcode/blind75/09_three_sum/README.md) | [three_sum.py](./leetcode/blind75/09_three_sum/three_sum.py) | [test_three_sum.py](./leetcode/blind75/09_three_sum/test_three_sum.py) |
| 10 | **Container With Most Water** | Two Pointers / Greedy | [README.md](./leetcode/blind75/10_container_with_most_water/README.md) | [container_with_most_water.py](./leetcode/blind75/10_container_with_most_water/container_with_most_water.py) | [test_container_with_most_water.py](./leetcode/blind75/10_container_with_most_water/test_container_with_most_water.py) |
| 11 | **Number of 1 Bits** | Bit Manipulation | [README.md](./leetcode/blind75/11_number_of_one_bits/README.md) | [number_of_one_bits.py](./leetcode/blind75/11_number_of_one_bits/number_of_one_bits.py) | [test_number_of_one_bits.py](./leetcode/blind75/11_number_of_one_bits/test_number_of_one_bits.py) |
| 12 | **Counting Bits** | Bit Manipulation / DP | [README.md](./leetcode/blind75/12_counting_bits/README.md) | [counting_bits.py](./leetcode/blind75/12_counting_bits/counting_bits.py) | [test_counting_bits.py](./leetcode/blind75/12_counting_bits/test_counting_bits.py) |
| 13 | **Missing Number** | Bit Manipulation / Math | [README.md](./leetcode/blind75/13_missing_number/README.md) | [missing_number.py](./leetcode/blind75/13_missing_number/missing_number.py) | [test_missing_number.py](./leetcode/blind75/13_missing_number/test_missing_number.py) |
| 14 | **Reverse Bits** | Bit Manipulation | [README.md](./leetcode/blind75/14_reverse_bits/README.md) | [reverse_bits.py](./leetcode/blind75/14_reverse_bits/reverse_bits.py) | [test_reverse_bits.py](./leetcode/blind75/14_reverse_bits/test_reverse_bits.py) |
| 15 | **Climbing Stairs** | Dynamic Programming | [README.md](./leetcode/blind75/15_climbing_stairs/README.md) | [climbing_stairs.py](./leetcode/blind75/15_climbing_stairs/climbing_stairs.py) | [test_climbing_stairs.py](./leetcode/blind75/15_climbing_stairs/test_climbing_stairs.py) |
| 16 | **Coin Change** | Dynamic Programming / BFS | [README.md](./leetcode/blind75/16_coin_change/README.md) | [coin_change.py](./leetcode/blind75/16_coin_change/coin_change.py) | [test_coin_change.py](./leetcode/blind75/16_coin_change/test_coin_change.py) |
| 17 | **Longest Increasing Subsequence** | Dynamic Programming | [README.md](./leetcode/blind75/17_longest_increasing_subsequence/README.md) | [longest_increasing_subsequence.py](./leetcode/blind75/17_longest_increasing_subsequence/longest_increasing_subsequence.py) | [test_longest_increasing_subsequence.py](./leetcode/blind75/17_longest_increasing_subsequence/test_longest_increasing_subsequence.py) |
| 18 | **Sum of Two Integers** | Bit Manipulation | [README.md](./leetcode/blind75/18_sum_of_two_integers/README.md) | [sum_of_two_integers.py](./leetcode/blind75/18_sum_of_two_integers/sum_of_two_integers.py) | [test_sum_of_two_integers.py](./leetcode/blind75/18_sum_of_two_integers/test_sum_of_two_integers.py) |
| 19 | **Longest Common Subsequence** | Dynamic Programming | [README.md](./leetcode/blind75/19_longest_common_subsequence/README.md) | [longest_common_subsequence.py](./leetcode/blind75/19_longest_common_subsequence/longest_common_subsequence.py) | [test_longest_common_subsequence.py](./leetcode/blind75/19_longest_common_subsequence/test_longest_common_subsequence.py) |

---

## Workflow & Tooling

### Scaffolding New LeetCode Problems

A Python utility is provided to automate scaffolding new Blind 75 LeetCode problem folders:

```bash
# Interactive mode (prompts for the problem name):
python3 create_new_leetcode.py

# Non-interactive mode (pass name via flag):
python3 create_new_leetcode.py -n "Combination Sum"
```

The script automatically:
1. Calculates the next sequence number (e.g., `18_combination_sum`).
2. Copies boilerplate files from [`00_template`](./leetcode/blind75/00_template/).
3. Renames the solution and test files (`combination_sum.py`, `test_combination_sum.py`).
4. Updates internal imports, class names, test functions, and pre-fills `README.md`.

### Code Quality & Formatting

The repository includes a `Makefile` configured for linting, formatting, and housekeeping:

```bash
# Format and check code style with black, isort, flake8, and mypy
make style

# Clean cache directories (__pycache__, .pytest_cache, .mypy_cache, .DS_Store)
make clean

# Run styling, tests, and cleanup
make tidy
```
