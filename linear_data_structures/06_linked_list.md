# Linked List

> A linked list is a linear data structure that includes a series of connected nodes. Each node stores the data and the address (reference) of the next node.

- Unlike arrays, linked list elements are not stored at contiguous memory locations

- A linked list can be imagined like a treasure hunt, where each clue points to the location of the next clue

- Nodes are dynamically allocated in memory, allowing efficient insertion and deletion without shifting elements

- Types of linked lists:

    - **Singly Linked List**: Navigation is forward only; each node contains data and a pointer to the next node, terminating at `NULL`

    - **Doubly Linked List**: Allows bidirectional navigation; each node contains data, a pointer to the next node, and a pointer to the previous node

    - **Circular Linked List**: The last node's `next` pointer loops back to the first node (`HEAD`) instead of pointing to `NULL`

### Instantiating a linked list

> A linked list is composed of dynamically allocated nodes connected by pointers. The linked list starting state involves the following components:

- `Node`: Contains two items - `data` (the value) and `next` (a pointer or reference to the next node)

- `HEAD`: A pointer that stores the address of the first node of the list and serves as the entry point

- `NULL`: The `next` pointer of the last node points to `NULL` (or `None` in Python), indicating the end of the list

```mermaid
flowchart LR
    HEAD(["HEAD"]) --> N1["Data 1 | Next"]
    N1 --> N2["Data 2 | Next"]
    N2 --> N3["Data 3 | Next"]
    N3 --> NULL["NULL"]
```

The linked list starting state involves the following steps:

1. Create a `Node` structure or class with `data` and set `next = NULL`

2. Initialize `HEAD = NULL` to represent an empty list

3. Allocate nodes, assign values, and link each node's `next` pointer to the subsequent node

4. Set `HEAD` to point to the first node

### Operations on a linked list

- `traverse`: Access and display each node of the linked list sequentially

- `insertBeginning`: Add a new node at the beginning of the list

- `insertEnd`: Add a new node at the end of the list

- `insertAfter`: Add a new node after a specified node or at a given position

- `deleteBeginning`: Remove the first node of the list

- `deleteEnd`: Remove the last node of the list

- `deleteNode`: Remove a specific node or a node at a given position

- `search`: Search for an element with a given key/value

- `sort`: Reorder the nodes in ascending or descending order

- `isEmpty`: Check if the linked list is empty (`HEAD == NULL`)

### Workings of Traverse

- This operation visits every node of the linked list from `HEAD` to `NULL`

- Initialize a temporary pointer pointing to the head: `temp = HEAD`

- Loop while `temp != NULL`:

    - Access or display `temp.data`

    - Advance to the next node: `temp = temp.next`

### Workings of insertBeginning

- This operation adds an element to the front of the linked list

- Allocate memory for `newNode` and assign its data

- Point `newNode.next` to the current `HEAD`

- Repoint `HEAD = newNode`

### Workings of insertEnd

- This operation adds an element to the end of the linked list

- Allocate memory for `newNode`, assign its data, and set `newNode.next = NULL`

- Check if the list is empty (`HEAD == NULL`) - if so, set `HEAD = newNode` and terminate

- Otherwise, traverse using a temporary pointer until `temp.next == NULL`

- Set `temp.next = newNode`

### Workings of insertAfter

- This operation inserts an element after a specified node or at a given position

- Allocate memory for `newNode` and assign its data

- Traverse to the node preceding the target insertion position (`prevNode`)

- Point `newNode.next` to `prevNode.next`

- Repoint `prevNode.next = newNode`

### Workings of deleteBeginning

- This operation removes the first node of the linked list

- Check if the list is empty (`HEAD == NULL`) and terminate if `true`

- Advance the head pointer to the second node: `HEAD = HEAD.next`

- Free or deallocate the memory of the original first node

### Workings of deleteEnd

- This operation removes the last node of the linked list

- Check if the list is empty (`HEAD == NULL`) and terminate if `true`

- If the list has only one element (`HEAD.next == NULL`), set `HEAD = NULL`

- Otherwise, traverse to the second-to-last node where `temp.next.next == NULL`

- Set `temp.next = NULL` and free the memory of the removed last node

### Workings of deleteNode

- This operation deletes a node at a given position or with a specific key

- Check if the list is empty (`HEAD == NULL`) and terminate if `true`

- If deleting the head node, set `HEAD = HEAD.next`

- Otherwise, traverse to the node immediately before the node to be deleted (`prevNode`)

- Update its `next` pointer to skip the target node: `prevNode.next = prevNode.next.next`

- Free or deallocate the memory of the deleted node

### Workings of Search

- This operation checks whether a node with a given key exists in the linked list

- Initialize a pointer `current = HEAD`

- Loop while `current != NULL`:

    - If `current.data == key`, return `true`

    - Advance `current = current.next`

- If the end of the list is reached without finding the key, return `false`

### Workings of Sort

- This operation reorders elements of the linked list (commonly using Bubble Sort)

- Initialize `current = HEAD`

- If `HEAD == NULL`, terminate the operation

- Loop while `current != NULL`:

    - Set `index = current.next`

    - While `index != NULL`:

        - If `current.data > index.data`, swap their values

        - Advance `index = index.next`

    - Advance `current = current.next`

### Complexity of Linked List Operations

| Operation | Time Complexity |
| :--- | :--- |
| **Search** | $O(n)$ |
| **Insert at Beginning** | $O(1)$ |
| **Insert at End / Middle** | $O(n)$ ($O(1)$ if pointer to location is known) |
| **Delete from Beginning** | $O(1)$ |
| **Delete from End / Middle** | $O(n)$ ($O(1)$ if pointer to location is known) |
| **Space Complexity** | $O(n)$ |

### Linked List vs Array

- **Memory Allocation**: Arrays use contiguous blocks of fixed size, whereas linked lists allocate memory dynamically for each node

- **Insertion / Deletion**: Inserting or deleting in an array requires shifting elements ($O(n)$), while linked lists only require breaking and rejoining pointers ($O(1)$ if position is known)

- **Access Time**: Arrays provide $O(1)$ random access via indexing, whereas linked lists require $O(n)$ sequential traversal from `HEAD`

- **Memory Overhead**: Linked lists require additional memory in every node to store pointer references (`next`)

### [Python implementation](./linked_list.py)

### Applications of Linked Lists

- In dynamic memory allocation schemes in operating systems

- As the underlying data structure for stacks, queues, deques, hash tables (chaining), and graphs (adjacency lists)

- In software undo / redo functionality (especially with doubly linked lists)

- In web browser navigation (back and forward buttons) and media player playlists (next and previous tracks)
