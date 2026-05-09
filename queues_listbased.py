class Queue:
    def __init__(self):
        self.items = []
    
    def __len__(self):
        return len(self.items)
    
    def is_empty(self):
        return len(self)==0
    
    def enqueue(self, data):
        self.items.append(data)
    
    def dequeue(self):
        if self.is_empty():
            return None
        return self.items.pop(0)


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
