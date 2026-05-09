class Node:
	def __init__(self, data):
		self.data = data
		self.next = self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.__len = 0
    
    def __len__(self):
        return self.__len
    
    def __iter__(self):
        current = self.head
        while current:
            yield current.data
            current = current.next
    
    def __repr__(self):
        string = ''
        current = self.head
        while current:
            string += f'{current.data}, '
            current = current.next
        
        return '[' + string[:-2] + ']'
    
    def __getitem__(self, key):
        s1, s2, s3 = key.indices(self.__len)
        
        obj = DoublyLinkedList()
        pointer = s1
        
        if abs(s3)!=s3:
            current = self.tail
            for _ in range(self.__len-s1-1):
                current = current.prev
            while pointer>s2:
                obj.append(current.data)
                pointer += s3
                for _ in range(abs(s3)):
                    if current:
                        current = current.prev
        else:
            current = self.head
            for _ in range(s1):
                current = current.next
            while pointer<s2 and current:
                obj.append(current.data)
                pointer += s3
                for _ in range(s3):
                    if current:
                        current = current.next
        
        return obj
    
    def append(self, data):
        new_node = Node(data)
        
        if len(self)==0:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        
        self.__len += 1
    
    def prepend(self, data):
        new_node = Node(data)
        
        if len(self)==0:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        
        self.__len += 1
    
    def insert(self, key, data):
        new_node = Node(data)
        
        current = self.head
        while current:
            if current.data==key:
                if current is self.tail:
                    self.append(data)
                else:
                    new_node.prev = current
                    new_node.next = current.next
                    current.next = new_node
                    new_node.next.prev = new_node
                    self.__len += 1
                return None
            
            current = current.next
        
        raise ValueError(f'{key} is not in list')
    
    def remove(self, key):
        current = self.head
        while current:
            if current.data==key:
                if current is self.head is self.tail:
                    self.head = self.tail = None
                elif current is self.head:
                    self.head = current.next
                    self.head.prev = None
                elif current is self.tail:
                    self.tail = current.prev
                    self.tail.next = None
                else:
                    current.next.prev = current.prev
                    current.prev.next = current.next
                self.__len -= 1
                return None
            
            current = current.next 
        
        raise ValueError(f'{key} is not in list')
    
    def index(self, key):
        current = self.head
        index = 0
        while current:
            if current.data==key:
                return index
            current = current.next
            index += 1
        
        raise ValueError(f'{key} is not in list')


if __name__=='__main__':
    lst = DoublyLinkedList()

    lst.append(5)
    lst.append(6)
    lst.insert(5, 100)
    print(lst)

    lst.prepend(150)
    lst.insert(6, 200)
    print(lst)

    lst.remove(200)
    print(lst)

    print(lst.index(100))
    print(len(lst))

    for i in lst:
        print(i)

    print(lst[-4::-2])
