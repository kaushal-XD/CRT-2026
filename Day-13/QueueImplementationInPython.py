class Node:
    def __init__(self,data = None,next = None):
        self.data = data
        self.next = next

class Queue :
    def __init__(self):
        self.front = None
        self.end = None

    def addToQueue(self,data):
        if self.front == None :
            self.front = Node(data)
            self.end = self.front
        
        else :
            node = Node(data)
            self.end.next = node 
            self.end = node 
    
    def dequeue(self):
        if self.front == None :
            raise Exception("Queue is Empty")
        ans = self.front.data
        self.front = self.front.next
        return ans

    def len(self):
        count = 0 
        if self.front == None :
            return 0
        itr = self.front
        while itr :
            count += 1
            itr = itr.next
        return count

    def print(self):
        s = ""
        itr = self.front
        while itr :
            s += (str(itr.data) + "-->")
            itr = itr.next
        print(s)

    def peekAtFrontOfQueue(self):
        if self.front == None :
            return None
        return self.front.data

if __name__ == "__main__" :
    q = Queue()
    print(q.peekAtFrontOfQueue())
    q.addToQueue(10)
    q.addToQueue(20)
    q.addToQueue(30)
    q.addToQueue(40)
    print(q.len())
    print(q.dequeue())
    print(q.len())
    print(q.peekAtFrontOfQueue())
    q.print()
