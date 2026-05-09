from stacks_3a import Stack

class Queue:
    def __init__(self):
        self.inbound = Stack()
        self.outbound = Stack()
    
    def __len__(self):
        return len(self.inbound)+len(self.outbound)
    
    def is_empty(self):
        return len(self)==0
    
    def enqueue(self, data):
        self.inbound.push(data)
    
    def dequeue(self):
        if self.outbound.is_empty():
           while not self.inbound.is_empty():
               self.outbound.push(self.inbound.pop())
        
        return self.outbound.pop()

if __name__=='__main__':
    q = Queue()
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    print('Removed:', q.dequeue())
    print('Size:', len(q))
    print('Is empty?:', q.is_empty())
    print('Removed:', q.dequeue())
    print('Removed:', q.dequeue())
    print('Is empty?:', q.is_empty())
