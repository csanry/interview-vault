from linked_list import LinkedList

ll = LinkedList()

ll.insert_at_beginning(2)
ll.insert_at_beginning(1)
ll.insert_at_end(4)
ll.insert_after(ll.head.next, 3)
print("Initial list:", ll.display())

print("Search for 3:", ll.search(3))
print("Search for 99:", ll.search(99))

ll.delete_beginning()
print("After delete_beginning:", ll.display())

ll.delete_end()
print("After delete_end:", ll.display())

ll.insert_at_beginning(5)
ll.insert_at_end(1)
print("Before sort:", ll.display())
ll.sort()
print("After sort:", ll.display())

ll.delete_node(1)
print("After delete_node at index 1:", ll.display())
