class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Queue:
    def __init__(self):
        self.head = self.tail = None
        self.__len = 0
    
    def __len__(self):
        return self.__len
    
    def is_empty(self):
        return len(self)==0
    
    def enqueue(self, data):
        new_node = Node(data)
        
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        
        self.__len += 1
    
    def dequeue(self):
        if self.is_empty():
            return None
        
        data = self.head.data
        self.head = self.head.next
        
        self.__len -= 1
        return data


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
