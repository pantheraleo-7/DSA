class Graph:
    def __init__(self, vertices):
        if isinstance(vertices, int):
            self.vertices = list(range(vertices))
            self.dict = {i: [] for i in range(vertices)}
        else:
            self.vertices = vertices
            self.dict = {i: [] for i in vertices}
    
    def add_edge(self, start, end):
        self.dict[start].append(end)
    
    def bfs(self, node):
        visited = [node]
        queue = [node]
        
        while queue:
            node = queue.pop(0)
            print(node, end=' ')

            for neighbour in self.dict[node]:
                if neighbour not in visited:
                    visited.append(neighbour)
                    queue.append(neighbour)
    
    def _dfs(self, node, visited):
        print(node, end=' ')
        for neighbour in self.dict[node]:
            if neighbour not in visited:
                visited.append(neighbour)
                self._dfs(neighbour, visited)
    
    def dfs(self, node):
        visited = [node]
        self._dfs(node, visited)


if __name__=='__main__':
    g1 = Graph(6)
    g1.add_edge(0, 1)
    g1.add_edge(0, 2)
    g1.add_edge(1, 3)
    g1.add_edge(1, 4)
    g1.add_edge(2, 5)
    g1.add_edge(4, 5)
    print(g1.dict)
    g1.bfs(0)
    print('\n\n')
    g2 = Graph(['A', 'B', 'S', 'C', 'G', 'D', 'F', 'E', 'H'])
    g2.add_edge('A', 'B')
    g2.add_edge('A', 'S')
    g2.add_edge('B', 'A')
    g2.add_edge('S', 'C')
    g2.add_edge('S', 'G')
    g2.add_edge('C', 'S')
    g2.add_edge('C', 'D')
    g2.add_edge('C', 'E')
    g2.add_edge('C', 'F')
    g2.add_edge('G', 'S')
    g2.add_edge('G', 'F')
    g2.add_edge('G', 'H')
    g2.add_edge('D', 'C')
    g2.add_edge('F', 'C')
    g2.add_edge('F', 'G')
    g2.add_edge('E', 'C')
    g2.add_edge('E', 'H')
    g2.add_edge('H', 'E')
    g2.add_edge('H', 'G')
    print(g2.dict)
    g2.dfs('A')
