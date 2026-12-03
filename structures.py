"""
structures.py
Struktur data buatan sendiri: Node, Queue (FIFO), dan Stack (LIFO).
Keduanya memakai linked list sehingga operasi utamanya berjalan O(1).
"""


class Node:
    """Satu elemen: menyimpan data dan penunjuk ke elemen berikutnya."""

    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    """Antrian FIFO (First In First Out): masuk di belakang, keluar dari depan."""

    def __init__(self):
        self.front = None
        self.rear = None
        self.count = 0

    def is_empty(self):
        return self.front is None

    def size(self):
        return self.count

    def enqueue(self, data):
        node = Node(data)
        if self.is_empty():
            self.front = node
        else:
            self.rear.next = node
        self.rear = node
        self.count += 1

    def dequeue(self):
        if self.is_empty():
            return None
        data = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self.count -= 1
        return data

    def peek(self):
        return None if self.is_empty() else self.front.data

    def to_list(self):
        """Mengembalikan isi antrian dari depan ke belakang."""
        hasil = []
        bantu = self.front
        while bantu is not None:
            hasil.append(bantu.data)
            bantu = bantu.next
        return hasil


class Stack:
    """Tumpukan LIFO (Last In First Out): masuk dan keluar dari atas."""

    def __init__(self):
        self.top = None
        self.count = 0

    def is_empty(self):
        return self.top is None

    def size(self):
        return self.count

    def push(self, data):
        node = Node(data)
        node.next = self.top
        self.top = node
        self.count += 1

    def pop(self):
        if self.is_empty():
            return None
        data = self.top.data
        self.top = self.top.next
        self.count -= 1
        return data

    def peek(self):
        return None if self.is_empty() else self.top.data

    def to_list(self):
        """Mengembalikan isi stack dari atas (terbaru) ke bawah (terlama)."""
        hasil = []
        bantu = self.top
        while bantu is not None:
            hasil.append(bantu.data)
            bantu = bantu.next
        return hasil
