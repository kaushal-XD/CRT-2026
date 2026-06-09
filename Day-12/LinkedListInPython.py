class Node :
    def __init__(self,data = None, next = None):
        self.data = data
        self.next = next

class LinkedList :
    def __init__(self):
        self.head = None

    def addNodeAtFront(self,data):
        temp = Node(data,self.head)
        self.head = temp
    
    def addNodeAtEnd(self,data):
        if self.head == None :
            self.head = Node(data,None)

        else :
            itr = self.head
            while itr.next :
                itr = itr.next 
            itr.next = Node(data)
    
    def len(self):
        count = 0
        itr = self.head
        while(itr):
            count += 1
            itr = itr.next
        return count

    def print(self):
        if self.head == None :
            print("Linked List is empty")
            return
        
        itr = self.head
        s = ""
        while(itr):
            s += (str(itr.data) + "-->")
            itr = itr.next
        print(s)

    def addValuesFromList(self,arr):
        self.head = Node(arr[0])
        temp = self.head
        for a in arr[1:]:
            temp.next = Node(a)
            temp = temp.next
    
    def removeAtIndex(self,index):
        if index < 0 or index >= self.len() :
            raise Exception("Invalid Index")
        if index == 0 :
            self.head = self.head.next
            return 
        else :
            itr = self.head 
            for _ in range(index-1):
                itr = itr.next
            itr.next = itr.next.next
            return

    def addAtIndex(self,index,data):
        if index < 0 or index > self.len() :
            raise Exception("Invalid Index")
        if index == 0 :
            self.addNodeAtFront(data)
            return
        if index == self.len():
            self.addNodeAtEnd(data)
            return 
        else :
            itr = self.head 
            for _ in range(index-1):
                itr = itr.next
            node = Node(data,itr.next)
            itr.next = node
            return


if __name__ == "__main__" :
    ll = LinkedList()
    ll.addValuesFromList([10,20,30])
    ll.addNodeAtFront(10)
    ll.addNodeAtEnd(20)
    ll.addNodeAtEnd(50)
    ll.print()
    print(ll.len())
    ll.addAtIndex(7,89)
    ll.print()