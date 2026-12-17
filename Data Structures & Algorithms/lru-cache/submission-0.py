class Node:
    def __init__(self, key, value) -> None:
        self.key, self.val = key, value
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.cache = {}  # map the key to node
        self.cap = capacity

        self.left, self.right = Node(-1, -1), Node(-1, -1)
        self.left.next, self.right.prev = self.right, self.left

    # remove node from link
    def remove(self, node):
        # sever link
        node.next.prev = node.prev
        node.prev.next = node.next

    # insert node at tail
    def insert(self, node):
        # add to tail of link
        old_tail = self.right.prev

        old_tail.next = node
        self.right.prev = node

        node.prev = old_tail
        node.next = self.right

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self.remove(node)
        self.insert(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            node.val = value
            self.insert(node)
            return
        # new cache input
        node = Node(key, value)
        self.cache[key] = node
        self.insert(node)

        if len(self.cache) > self.cap:
            # remove LRU from cache
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]
