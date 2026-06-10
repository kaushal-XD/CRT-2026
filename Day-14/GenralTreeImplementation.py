class TreeNode :
    def __init__(self,data):
        self.data = data
        self.children = []
        self.parent = None

    def addnode(self,data):
        data.parent = self
        self.children.append(data)
    
    def printTree(self):
        spaces = " "*self.getLevel()*3
        print(spaces + str(self.data))
        if self.children :
            for child in self.children :
                child.printTree()

    def getLevel(self):
        level = 0
        temp = self.parent
        while temp :
            level += 1
            temp = temp.parent
        return level 



def build_Tree():
    root = TreeNode(10)
    childnode1 = TreeNode(4)
    childnode2 = TreeNode(7)
    cn3 = TreeNode(9)
    root.addnode(childnode1)
    root.addnode(childnode2)
    root.addnode(cn3)
    cn4 = TreeNode(3)
    childnode1.addnode(cn4)
    root.printTree()
    print(cn4.getLevel())

        

if __name__ == "__main__" :
    build_Tree()