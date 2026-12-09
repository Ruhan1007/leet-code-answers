from collections import deque

class Solution:
    def findMinStep(self, board: str, hand: str) -> int:
        # Helper to simulate chain-reaction removals
        def clean(s: str) -> str:
            stack = []
            for ch in s:
                # If the top group has >= 3 identical balls and the incoming char is different, pop it
                if stack and stack[-1][0] != ch and stack[-1][1] >= 3:
                    stack.pop()
                if stack and stack[-1][0] == ch:
                    stack[-1][1] += 1
                else:
                    stack.append([ch, 1])
            
            # Final check for the last group on the stack
            if stack and stack[-1][1] >= 3:
                stack.pop()
                
            return "".join(ch * count for ch, count in stack)

        start_hand = "".join(sorted(hand))
        queue = deque([(board, start_hand, 0)])
        visited = {(board, start_hand)}

        while queue:
            curr_board, curr_hand, steps = queue.popleft()

            for i in range(len(curr_board) + 1):
                for j in range(len(curr_hand)):
                    # Pruning 1: Skip duplicate balls in hand
                    if j > 0 and curr_hand[j] == curr_hand[j - 1]:
                        continue
                    
                    # Pruning 2: Avoid symmetric insertions (e.g., inserting 'R' before vs after 'R')
                    if i > 0 and curr_board[i - 1] == curr_hand[j]:
                        continue
                    
                    # Pruning 3: Only insert if matching neighbor OR splitting two identical balls
                    worth_inserting = False
                    if i < len(curr_board) and curr_board[i] == curr_hand[j]:
                        worth_inserting = True
                    elif 0 < i < len(curr_board) and curr_board[i - 1] == curr_board[i] and curr_board[i] != curr_hand[j]:
                        worth_inserting = True
                    
                    if not worth_inserting:
                        continue
                    
                    next_board = clean(curr_board[:i] + curr_hand[j] + curr_board[i:])
                    if not next_board:
                        return steps + 1
                    
                    next_hand = curr_hand[:j] + curr_hand[j + 1:]
                    if (next_board, next_hand) not in visited:
                        visited.add((next_board, next_hand))
                        queue.append((next_board, next_hand, steps + 1))

        return -1