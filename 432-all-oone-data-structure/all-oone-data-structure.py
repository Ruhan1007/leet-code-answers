class Node:
    def __init__(self, count):
        self.count = count
        self.keys = set()
        self.prev = None
        self.next = None


class AllOne:

    def __init__(self):
        self.head = Node(0)
        self.tail = Node(0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.nodes = {}

    def insert_after(self, prev_node, new_node):
        new_node.next = prev_node.next
        new_node.prev = prev_node
        prev_node.next.prev = new_node
        prev_node.next = new_node

    def remove_node(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def inc(self, key: str) -> None:
        if key in self.nodes:
            curr = self.nodes[key]
            next_node = curr.next
            count = curr.count + 1

            if next_node == self.tail or next_node.count != count:
                new_node = Node(count)
                self.insert_after(curr, new_node)
                next_node = new_node

            next_node.keys.add(key)
            self.nodes[key] = next_node
            curr.keys.remove(key)

            if not curr.keys:
                self.remove_node(curr)

        else:
            first = self.head.next

            if first == self.tail or first.count != 1:
                new_node = Node(1)
                self.insert_after(self.head, new_node)
                first = new_node

            first.keys.add(key)
            self.nodes[key] = first

    def dec(self, key: str) -> None:
        curr = self.nodes[key]
        count = curr.count - 1

        if count == 0:
            del self.nodes[key]
        else:
            prev_node = curr.prev

            if prev_node == self.head or prev_node.count != count:
                new_node = Node(count)
                self.insert_after(prev_node, new_node)
                prev_node = new_node

            prev_node.keys.add(key)
            self.nodes[key] = prev_node

        curr.keys.remove(key)

        if not curr.keys:
            self.remove_node(curr)

    def getMaxKey(self) -> str:
        if self.tail.prev == self.head:
            return ""
        return next(iter(self.tail.prev.keys))

    def getMinKey(self) -> str:
        if self.head.next == self.tail:
            return ""
        return next(iter(self.head.next.keys))