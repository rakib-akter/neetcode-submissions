class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.length:
            return -1

        current = self.head

        for i in range(index):
            current = current.next

        return current.val

    def insertHead(self, val: int) -> None:
        newNode = Node(val)
        newNode.next = self.head
        self.head = newNode

        if self.tail is None:
            self.tail = newNode

        self.length += 1

    def insertTail(self, val: int) -> None:
        newNode = Node(val)

        if self.head is None:
            self.head = newNode
        else:
            self.tail.next = newNode

        self.tail = newNode
        self.length += 1

    def remove(self, index: int) -> bool:
        if index < 0 or index >= self.length:
            return False

        if index == 0:
            self.head = self.head.next

            if self.head is None:
                self.tail = None
        else:
            current = self.head

            for i in range(index - 1):
                current = current.next

            current.next = current.next.next

            if current.next is None:
                self.tail = current

        self.length -= 1
        return True

    def getValues(self) -> List[int]:
        values = []
        current = self.head

        while current is not None:
            values.append(current.val)
            current = current.next

        return values