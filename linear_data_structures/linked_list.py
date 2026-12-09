# Linked list implementation
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head: Node = None

    # Check if the linked list is empty
    def is_empty(self):
        return self.head is None

    # Insert at the beginning: O(1)
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert at the end: O(n)
    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return

        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    # Insert after a given node: O(1) when node reference is known
    def insert_after(self, prev_node: Node, data):
        if prev_node is None:
            print("The given previous node must not be None.")
            return

        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node

    # Delete from the beginning: O(1)
    def delete_beginning(self):
        if self.head is None:
            return None
        temp = self.head
        self.head = self.head.next
        return temp.data

    # Delete from the end: O(n)
    def delete_end(self):
        if self.head is None:
            return None
        if self.head.next is None:
            temp = self.head
            self.head = None
            return temp.data

        second_last = self.head
        while second_last.next.next:
            second_last = second_last.next
        temp = second_last.next
        second_last.next = None
        return temp.data

    # Delete a node by position (0-indexed): O(n)
    def delete_node(self, position):
        if self.head is None:
            return None

        temp = self.head
        if position == 0:
            self.head = temp.next
            return temp.data

        for _ in range(position - 1):
            temp = temp.next
            if temp is None:
                break

        if temp is None or temp.next is None:
            return None

        next_node = temp.next.next
        deleted_data = temp.next.data
        temp.next = next_node
        return deleted_data

    # Search for an element: O(n)
    def search(self, key):
        current = self.head
        while current is not None:
            if current.data == key:
                return True
            current = current.next
        return False

    # Sort elements (Bubble Sort): O(n^2)
    def sort(self):
        if self.head is None:
            return

        current = self.head
        while current is not None:
            index = current.next
            while index is not None:
                if current.data > index.data:
                    current.data, index.data = index.data, current.data
                index = index.next
            current = current.next

    # Display elements of the linked list
    def display(self):
        elements = []
        temp = self.head
        while temp:
            elements.append(temp.data)
            temp = temp.next
        return elements


"""
A linked list is a linear data structure of connected nodes, where each node
stores its data and a reference to the next node.

Time Complexities:
- Search: O(n)
- Insert at Beginning: O(1)
- Insert at End / After Node: O(n) / O(1)
- Delete at Beginning: O(1)
- Delete at End / By Position: O(n) / O(1)
Space Complexity: O(n)
"""
