class Solution:
    def circularArrayLoop(self, nums: List[int]) -> bool:
        n = len(nums)

        for i in range(n):
            if nums[i] == 0:
                continue

            direction = nums[i] > 0
            slow = fast = i

            while True:
                slow = (slow + nums[slow]) % n

                if nums[slow] == 0 or (nums[slow] > 0) != direction:
                    break

                fast = (fast + nums[fast]) % n

                if nums[fast] == 0 or (nums[fast] > 0) != direction:
                    break

                fast = (fast + nums[fast]) % n

                if nums[fast] == 0 or (nums[fast] > 0) != direction:
                    break

                if slow == fast:
                    if slow == (slow + nums[slow]) % n:
                        break
                    return True

            slow = i
            while nums[slow] != 0 and (nums[slow] > 0) == direction:
                next_index = (slow + nums[slow]) % n
                nums[slow] = 0
                slow = next_index

        return False