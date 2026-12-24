
class Solution:
    def splitListToParts(self, head: Optional[ListNode], k: int) -> List[Optional[ListNode]]:
        # Count total number of nodes
        length = 0
        curr = head

        while curr:
            length += 1
            curr = curr.next

        # Calculate size of each part
        size = length // k
        extra = length % k

        result = []
        curr = head

        for i in range(k):
            part_head = curr
            part_size = size + (1 if i < extra else 0)

            # Move to the end of current part
            for j in range(part_size - 1):
                if curr:
                    curr = curr.next

            # Disconnect current part
            if curr:
                next_part = curr.next
                curr.next = None
                curr = next_part

            result.append(part_head)

        return result
