class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        self.__len = 0
    
    def __len__(self):
        return self.__len
    
    def is_empty(self):
        return len(self)==0
    
    def push(self, data):
        new_node = Node(data)
        
        new_node.next = self.top
        self.top = new_node

        self.__len += 1

    def pop(self):
        if self.is_empty():
            return None
        
        data = self.top.data
        self.top = self.top.next

        self.__len -= 1
        return data
    
    def peek(self):
        if self.is_empty():
            return None
        return self.top.data


if __name__=='__main__':
    stack = Stack()
    print('is empty?:', stack.is_empty())
    stack.push(10)
    stack.push(20)
    stack.push(30)
    print(stack.items)
    print('is empty?:', stack.is_empty())
    print('removed:', stack.pop())
    print('last item:', stack.peek())
    print('removed:', stack.pop())
    print(stack.items)
