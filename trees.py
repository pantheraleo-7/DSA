class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None
    
    def insert(self, data):
        node = Node(data)
        if self.root is None:
            self.root = node
        else:
            current = self.root
            while True:
                if data<current.data:
                    if current.left is None:
                        current.left = node
                        return
                    current = current.left
                else:
                    if current.right is None:
                        current.right = node
                        return
                    current = current.right
    
    def delete(self, data):
        parent, node = self._find_node(data)
        
        if parent is None and (node.right is None or node.left is None):
            if node.right is node.left is None:
                self.root = None
            if node.right is None:
                self.root = node.left
            if node.left is None:
                self.root = node.right
            return
        
        if node.right is None:
            if parent.right is node:
                parent.right = node.left
            if parent.left is node:
                parent.left = node.left
        elif node.left is None:
            if parent.right is node:
                parent.right = node.right
            if parent.left is node:
                parent.left = node.right
        else:
            min = self._find_min_node(node.right)
            self.delete(min.data)
            node.data = min.data

    def _find_node(self, data):
        parent = None
        current = self.root
        while current:
            if data<current.data:
                parent = current
                current = current.left
            elif data>current.data:
                parent = current
                current = current.right
            else:
                return parent, current
        
        raise ValueError(f'{data} not in tree')
    
    def search(self, data):
        try:
            self._find_node(data)
        except ValueError:
            return False
        else:
            return True

    def _find_min_node(self, root):
        if root is None: return None
        current = root
        while current.left:
            current = current.left
        return current
    
    def minimum(self):
        min = self._find_min_node(self.root)
        return None if min is None else min.data
    
    def _find_max_node(self, root):
        if root is None: return None
        current = root
        while current.right:
            current = current.right
        return current
    
    def maximum(self):
        max = self._find_max_node(self.root)
        return None if max is None else max.data
    
    def _dfs(self, node):
        if node is not None:
            self._dfs(node.left)
            print(node.data)
            self._dfs(node.right)
    
    def dfs(self):
        self._dfs(self.root)
    
    def bfs(self):
        if self.root is not None:
            queue = [self.root]
            while queue:
                m = queue.pop(0)
                print(m.data)
                if m.left is not None: queue.append(m.left)
                if m.right is not None: queue.append(m.right)


if __name__=='__main__':
    bst = BinarySearchTree()
    bst.insert(0)
    bst.insert(3)
    bst.insert(2)
    bst.insert(-1)
    bst.insert(-5)
    bst.bfs()
    print()
    bst.dfs()
    print()
    bst.delete(0)
    bst.dfs()
    print()
    print(bst.search(-1))
    print(bst.search(100))