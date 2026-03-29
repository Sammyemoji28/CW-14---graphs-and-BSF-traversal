
class Graph():
    def __init__(self):
        self.neighbors = {}

    def addNeighbors(self, v1, v2):
        if v1 not in self.neighbors:
            self.neighbors[v1] = []
        if v2 not in self.neighbors:
            self.neighbors[v2] = []

        # - appending neighbors
        self.neighbors[v1].append(v2)
        self.neighbors[v2].append(v1)
        print(self.neighbors)

    def bsfTraversal(self, start):
        visited = []
        bsfQueue = [start]
        while bsfQueue:
            currentV = bsfQueue.pop(0)
            if currentV not in visited:
                visited.append(currentV)
                print(f"Currently visiting vertex {currentV}!")
                for neighbor in self.neighbors[currentV]:
                    if neighbor not in visited:
                        bsfQueue.append(neighbor)
                


graph = Graph()
graph.addNeighbors(1, 2)
graph.addNeighbors(3, 2)
graph.addNeighbors(4, 5)
graph.addNeighbors(1, 4)
graph.addNeighbors(1, 5)
graph.bsfTraversal(3)