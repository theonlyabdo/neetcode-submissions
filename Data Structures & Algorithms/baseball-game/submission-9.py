class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for op in operations:
            if op == '+':
                num1 = stack[-1]
                num2 = stack[-2]

                stack.append(num1 + num2)
            
            elif op == 'C':
                stack.pop()

            elif op == 'D':
                stack.append(2*stack[-1])

            else:
                stack.append(int(op))
            print(stack)
        score = 0

        for s in stack:
            score += s
        return score