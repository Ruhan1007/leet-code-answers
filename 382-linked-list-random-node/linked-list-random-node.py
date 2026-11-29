class Solution:

    def __init__(self, head: Optional[ListNode]):
        self.head = head

    def getRandom(self) -> int:
        import random

        result = self.head.val
        node = self.head
        count = 1

        while node:
            if random.randint(1, count) == 1:
                result = node.val
            node = node.next
            count += 1

        return result