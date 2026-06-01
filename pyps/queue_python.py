class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0

    def is_empty(self):
        return self.head is None

    def push(self, value):
        new_node = Node(value)
        if self.is_empty():
            self.head = new_node
        else:
            self.tail.next = new_node
        self.tail = new_node
        self.count += 1
        return True

    def pop(self):
        if self.is_empty():
            return None, False
        value = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.count -= 1
        return value, True

    def peek(self):
        if self.is_empty():
            return None, False
        return self.head.data, True

    def clear(self):
        self.head = None
        self.tail = None
        self.count = 0

    def get_all_elements(self):
        elements = []
        current = self.head
        while current is not None:
            elements.append(current.data)
            current = current.next
        return elements

    def __len__(self):
        return self.count