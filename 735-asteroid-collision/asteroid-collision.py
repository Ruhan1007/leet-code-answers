class Solution:
    def asteroidCollision(self, asteroids):
        stack = []
        for a in asteroids:
            alive = True
            # Only collision case: a moving left (a < 0) meets a right-mover on stack top
            while alive and a < 0 and stack and stack[-1] > 0:
                if stack[-1] < -a:        # top smaller → top explodes
                    stack.pop()
                elif stack[-1] == -a:     # equal → both explode
                    stack.pop()
                    alive = False
                else:                     # top bigger → current explodes
                    alive = False
            if alive:
                stack.append(a)
        return stack