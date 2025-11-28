class SparseSet:
    def __init__(self, max_n):
        self.sparse = [-1] * max_n
        self.dense = [None] * max_n
        self.size = 0

class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashMap:
    def __init__(self, capacity=101):
        self.capacity = capacity
        self.bucket = [None] * capacity
        self.count = 0

    def _hash(self, key):
        if isinstance(key, int):
            return key % self.capacity
        
        h = 0
        for c in key:
            h = (h * 31 + ord(c)) % self.capacity
        return h

    def insert(self, key, value):
        index = self._hash(key)
        node = self.bucket[index]

        while node:
            if node.key == key:
                node.value = value
                return
            node = node.next

        new_node = Node(key, value)
        new_node.next = self.bucket[index]
        self.bucket[index] = new_node
        self.count += 1

    def get(self, key):
        index = self._hash(key)
        node = self.bucket[index]

        while node:
            if node.key == key:
                return node.value
            node = node.next

        return None

    def delete(self, key):
        index = self._hash(key)
        node = self.bucket[index]
        prev = None

        while node:
            if node.key == key:
                if prev:
                    prev.next = node.next
                else:
                    self.bucket[index] = node.next
                self.count -= 1
                return True
            prev = node
            node = node.next

        return False

    def size(self):
        return self.count

class StackNode:
    def __init__(self, value):
        self.value = value
        self.next = None


class Stack:
    def __init__(self):
        self.top = None  
        self.size = 0

    def push(self, value):
        new_node = StackNode(value)
        new_node.next = self.top   
        self.top = new_node
        self.size += 1

    def pop(self):
        if self.top is None:
            return None
        
        removed_value = self.top.value
        self.top = self.top.next  
        self.size -= 1
        return removed_value

    def is_empty(self):
        return self.top is None
    
class RatingNode:
    def __init__(self, rating, song):
        self.rating = rating
        self.song = song

class MinHeap:
    def __init__(self):
        self.data = []

    def insert(self, node):
        self.data.append(node)
        self._bubble_up(len(self.data) - 1)

    def _bubble_up(self, index):
        parent = (index - 1) // 2
        while index > 0 and self.data[index].rating < self.data[parent].rating:
            self.data[index], self.data[parent] = self.data[parent], self.data[index]
            index = parent
            parent = (index - 1) // 2

    def get_min(self):
        if not self.data:
            return None
        return self.data[0]  
    
class MaxHeap:
    def __init__(self):
        self.data = []

    def insert(self, node):
        self.data.append(node)
        self._bubble_up(len(self.data) - 1)

    def _bubble_up(self, index):
        parent = (index - 1) // 2
        while index > 0 and self.data[index].rating > self.data[parent].rating:
            self.data[index], self.data[parent] = self.data[parent], self.data[index]
            index = parent
            parent = (index - 1) // 2

    def get_max(self):
        if not self.data:
            return None
        return self.data[0] 



