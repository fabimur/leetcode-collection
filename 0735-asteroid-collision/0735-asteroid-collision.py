class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []

        for ast in asteroids:
            alive = True
            while alive and ast < 0 and stack and stack[-1] > 0:
                if stack[-1] < -ast:
                    stack.pop()          # el positivo del tope se destruye, seguimos
                elif stack[-1] == -ast:
                    stack.pop()          # se destruyen ambos
                    alive = False
                else:
                    alive = False        # ast se destruye

            if alive:
                stack.append(ast)

        return stack