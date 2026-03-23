from dll import Node, DoublyLinkedList
import random


class Playlist(DoublyLinkedList):
    def __init__(self):
        super().__init__()
        self.current = None
        self.is_shuffle = False
        self.shuffle_order = []
        self.shuffle_index = 0

    def add_song(self, song_data: dict):
        new_node = Node(song_data)
        self.insert_at_end(new_node)

        if self.current is None:
            self.current = self.start

    def play(self):
        if self.current is None:
            print("No song is playing")
            return

        print()
        print("Now playing:")
        print(f"Name: {self.current.data['name']}")
        print(f"Artist: {self.current.data['artist']}")
        print(f"Album: {self.current.data['album']}")

    def enable_shuffle(self):
        if self.start is None:
            print("No songs in playlist")
            return

        self.shuffle_order = []

        for node in self:
            self.shuffle_order.append(node)

        random.shuffle(self.shuffle_order)

        self.is_shuffle = True
        self.shuffle_index = 0
        self.current = self.shuffle_order[self.shuffle_index]

        print("Shuffle mode activated")

    def disable_shuffle(self):
        if self.current is None:
            print("No songs in playlist")
            return

        self.is_shuffle = False
        self.shuffle_order = []
        self.shuffle_index = 0

        print("Shuffle mode deactivated")

    def next(self):
        if self.current is None:
            print("No songs in playlist")
            return

        if self.is_shuffle:
            if self.shuffle_index == len(self.shuffle_order) - 1:
                print("You are at the end of the shuffled playlist")
                return

            self.shuffle_index += 1
            self.current = self.shuffle_order[self.shuffle_index]
            self.play()
            return

        if self.current.next is None:
            print("You are at the end of the playlist")
            return

        self.current = self.current.next
        self.play()

    def previous(self):
        if self.current is None:
            print("No songs in playlist")
            return

        if self.is_shuffle:
            if self.shuffle_index == 0:
                print("You are at the beginning of the shuffled playlist")
                return

            self.shuffle_index -= 1
            self.current = self.shuffle_order[self.shuffle_index]
            self.play()
            return

        if self.current.prev is None:
            print("You are at the beginning of the playlist")
            return

        self.current = self.current.prev
        self.play()