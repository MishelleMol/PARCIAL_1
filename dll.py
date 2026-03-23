

class Node:
    def __init__(self, data: any):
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
        return "\n" + "<-->".join(nodes)

    def __iter__(self):
        node = self.start

        while node is not None:
            yield node
            node = node.next

    def __len__(self):
        length = 0
        for _ in self:
            length += 1
        return length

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
        if self.end is None:
            self.start = element
            self.end = element
            return

        self.end.next = element
        element.prev = self.end
        self.end = element