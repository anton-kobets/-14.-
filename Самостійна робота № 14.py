class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def pop(self):
        if self.head is None:
            raise IndexError("pop з порожнього списку")
        if self.head.next is None:
            data = self.head.data
            self.head = None
            return data
        current = self.head
        while current.next.next is not None:
            current = current.next
        data = current.next.data
        current.next = None
        return data

    def pop_first(self):
        if self.head is None:
            raise IndexError("pop_first з порожнього списку")
        data = self.head.data
        self.head = self.head.next
        return data

    def __str__(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.data))
            current = current.next
        parts.append("None")
        return " -> ".join(parts)


linked_list = LinkedList()
linked_list.append(10)
linked_list.append(20)
linked_list.pop_first()
linked_list.prepend(5)
linked_list.append(30)
linked_list.pop()
linked_list.append(40)

print(f"Linked List: {linked_list}")