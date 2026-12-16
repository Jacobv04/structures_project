class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.previous_node = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.tail = new_node
        new_node.next_node = self.head
        self.head = new_node
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
        else:
            self.tail.next_node = new_node
        self.tail = new_node
        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None
        temp = self.head.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
            self._size -= 1
            return temp
        self.head = self.head.next_node
        if self.head is None:
            self.tail = None
        self._size -= 1
        return temp

    def remove_from_end(self):
        if self.tail is None:
            return None
        temp = self.tail.value
        if self.head is self.tail:
            self.head = None
            self.tail = None
            self._size -= 1
            return temp
        point = self.head
        while point.next_node is not self.tail:
            point = point.next_node
        self.tail = point
        point.next_node = None
        self._size -= 1
        return temp

    def remove_value(self, value):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        if self.head is self.tail:
            return None

        point = self.head.next_node
        prev = self.head
        while point.value != value:
            if point is self.tail:
                return None
            point = point.next_node
            prev = prev.next_node

        if point is self.tail:
            return self.remove_from_end()

        temp = point.value
        prev.next_node = point.next_node
        point.next_node = None
        self._size -= 1
        return temp

    def find(self, value):
        if self.head is None:
            return None
        point = self.head
        while point.value != value:
            if point is self.tail:
                return None
            point = point.next_node
        return point

    def to_list(self):
        ans = []
        if self.head is None:
            return ans
        point = self.head
        while point is not self.tail:
            ans.append(point.value)
            point = point.next_node
        ans.append(point.value)
        return ans

    def count_elements(self):
        return self._size

    def display(self):
        print(self.to_list())


class DoublyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.tail = new_node
            self.head = new_node
        else:
            new_node.next_node = self.head
            self.head.previous_node = new_node
            self.head = new_node
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
        else:
            self.tail.next_node = new_node
            new_node.previous_node = self.tail
        self.tail = new_node
        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None
        temp = self.head.value
        if self.head is self.tail:
            self.head = None
            self.tail = None
            self._size -= 1
            return temp
        self.head = self.head.next_node
        if self.head is None:
            self.tail = None
        else:
            self.head.previous_node = None
        self._size -= 1
        return temp

    def remove_from_end(self):
        if self.tail is None:
            return None
        temp = self.tail.value
        if self.head is self.tail:
            self.head = None
            self.tail = None
            self._size -= 1
            return temp
        self.tail = self.tail.previous_node
        if self.tail is None:
            self.head = None
        else:
            self.tail.next_node = None
        self._size -= 1
        return temp

    def remove_value(self, value):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        if self.head is self.tail:
            return None

        point = self.head.next_node
        while point.value != value:
            if point is self.tail:
                return None
            point = point.next_node

        if point is self.tail:
            return self.remove_from_end()

        temp = point.value
        point.previous_node.next_node = point.next_node
        point.next_node.previous_node = point.previous_node
        point.next_node = None
        point.previous_node = None
        self._size -= 1
        return temp

    def to_list_reverse(self):
        ans = []
        if self.tail is None:
            return ans
        point = self.tail
        while point is not self.head:
            ans.append(point.value)
            point = point.previous_node
        ans.append(point.value)
        return ans

class CircularSinglyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value):
        super().add_at_beginning(value)
        self.tail.next_node = self.head

    def add_at_end(self, value):
        super().add_at_end(value)
        self.tail.next_node = self.head

    def remove_from_beginning(self):
        temp = super().remove_from_beginning()
        if self.tail is not None:
            self.tail.next_node = self.head
        return temp

    def remove_from_end(self):
        temp = super().remove_from_end()
        if self.tail is not None:
            self.tail.next_node = self.head
        return temp

    def remove_value(self, value):
        temp = super().remove_value(value)
        if self.tail is not None:
            self.tail.next_node = self.head
        return temp


class CircularDoublyLinkedList(DoublyLinkedList):
    def add_at_beginning(self, value):
        super().add_at_beginning(value)
        self.tail.next_node = self.head
        self.head.previous_node = self.tail

    def add_at_end(self, value):
        super().add_at_end(value)
        self.tail.next_node = self.head
        self.head.previous_node = self.tail

    def remove_from_beginning(self):
        temp = super().remove_from_beginning()
        if self.tail is not None:
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        return temp

    def remove_from_end(self):
        temp = super().remove_from_end()
        if self.tail is not None:
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        return temp

    def remove_value(self, value):
        temp = super().remove_value(value)
        if self.tail is not None:
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        return temp

class QueueFIFO:
    def __init__(self):
        self.queue = SinglyLinkedList()

    def enqueue(self, value):
        self.queue.add_at_end(value)

    def dequeue(self):
        return self.queue.remove_from_beginning()

    def peek(self):
        if self.queue.head is None:
            return None
        return self.queue.head.value

class StackLIFO:
    def __init__(self):
        self.stack = SinglyLinkedList()

    def push(self, value):
        self.stack.add_at_beginning(value)

    def pop(self):
        return self.stack.remove_from_beginning()

