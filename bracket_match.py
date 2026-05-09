from stacks_3a import Stack

def is_balanced(expr):
    stack = Stack()
    brackets = {')': '(', '}': '{', ']': '['}
    
    for char in expr:
        if char in '([{':
            stack.push(char)
        elif char in ')]}':
            if stack.pop()!=brackets[char]:
                return False
    return stack.is_empty()

if __name__=='__main__':
    expr1 = '({[hello]})'
    print(f'is {expr1} balanced?:', is_balanced(expr1))
    expr2 = '({[hello}])'
    print(f'is {expr2} balanced?:', is_balanced(expr2))
