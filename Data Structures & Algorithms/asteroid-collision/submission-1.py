class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for ast in asteroids:
            # st is right, ast is left
            while stack and stack[-1] > 0 and ast < 0: 
                diff = stack[-1]  + ast
                if diff < 0:
                    stack.pop()
                elif diff > 0:
                    ast = 0
                else:
                    ast = 0
                    stack.pop()
            if ast:
                stack.append(ast)
        return stack