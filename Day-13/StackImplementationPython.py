class Node :
    def __init__(self,data = None,next = None):
        self.data = data
        self.next = next

class Stack :
    def __init__(self):
        self.top = None 

    def addToStack(self,data) :
        node = Node(data, self.top)
        self.top = node
    
    def popFromStack(self):
        if self.top == None :
            raise Exception("Stack is empty.")
        ans = self.top.data
        self.top = self.top.next
        return ans
    
    def peekAtStack(self):
        if self.top == None :
            return None
        return self.top.data
    
    def len(self):
        count = 0 
        if self.top == None :
            return 0
        itr = self.top
        while itr :
            count += 1
            itr = itr.next
        return count

    def print(self):
        s = ""
        itr = self.top
        while(itr):
            s += (str(itr.data) + "\n |\n")
            itr = itr.next
        print(s)
    
if __name__ == "__main__" :
    st = Stack()
    st.addToStack(10)
    st.addToStack(20)
    st.addToStack(30)
    st.print()
    print(st.len())
    print(st.popFromStack())
    print(st.peekAtStack())
    print(st.len())
    st.addToStack(50)
    st.addToStack(70)
    st.print()

