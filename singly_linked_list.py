class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None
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
    
    def append(self, data):
        new_node = Node(data)

        if len(self)==0:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        
        self.__len += 1
    
    def prepend(self, data):
        new_node = Node(data)

        if len(self)==0:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        
        self.__len += 1
    
    def insert(self, key, data):
        new_node = Node(data)

        current = self.head
        while current:
            if current.data==key:
                new_node.next = current.next
                current.next = new_node
                self.__len += 1
                return None
            
            current = current.next
        
        raise ValueError(f'{key} is not in list')
    
    def remove(self, key):
        behind = self.head
        current = self.head
        while current:
            if current.data==key:
                if current is self.head:
                    self.head = current.next
                else:
                    behind.next = current.next
                self.__len -= 1
                return None
            
            behind = current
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
    lst = SinglyLinkedList()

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
