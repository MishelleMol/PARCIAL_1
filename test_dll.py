from dll import Node, DoublyLinkedList


def main():
    dll = DoublyLinkedList()

    node_a = Node("A")
    node_b = Node("B")
    node_c = Node("C")

    print("Insert at beginning:")
    dll.insert_at_beginning(node_a)
    print(dll)

    dll.insert_at_beginning(node_b)
    print(dll)

    print("Insert at end:")
    dll.insert_at_end(node_c)
    print(dll)

    print("Length:")
    print(len(dll))

    print("Traverse:")
    dll.traverse()


if __name__ == "__main__":
    main()