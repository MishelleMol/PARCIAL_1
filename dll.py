

class Node:
    def __init__(self, data: dict):
        self.data = data
        self.next = None
        self.prev = None

    def __repr__(self):
        return f"|DATA: {self.data}|"


class DoublyLinkedList:
    def __init__(self):
        self.start = None
        self.end = None

    def __repr__(self):
        nodes = ["START"]

        for node in self:
            nodes.append(str(node.data))

        nodes.append("NIL")
        return "\n" + " <--> ".join(nodes)

    def __iter__(self):
        current = self.start

        while current is not None:
            yield current
            current = current.next

    def __len__(self):
        counter = 0

        for _ in self:
            counter += 1

        return counter

    def traverse(self):
        for node in self:
            print(node.data)

    def insert_at_beginning(self, element: Node):
        if self.start is None:
            self.start = element
            self.end = element
            return

        element.next = self.start
        self.start.prev = element
        self.start = element

    def insert_at_end(self, element: Node):
        if self.start is None:
            self.start = element
            self.end = element
            return

        self.end.next = element
        element.prev = self.end
        self.end = element