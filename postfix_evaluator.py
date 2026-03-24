from stack import Stack

class PostfixEvaluator:
    def evaluate(self, expression):
        stack = Stack()
        tokens = expression.split()

        for token in tokens:
            if token.isdigit():
                stack.push(int(token))
            else:
                b = stack.pop()
                a = stack.pop()

                if token == '+':
                    stack.push(a + b)
                elif token == '-':
                    stack.push(a - b)
                elif token == '*':
                    stack.push(a * b)
                elif token == '/':
                    stack.push(a / b)

        return stack.pop()