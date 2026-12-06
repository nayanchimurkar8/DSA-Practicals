class Node:

    def __init__(self,value):
        self.data =value
        self.next =None
class stack:
    def __init__ (self):
        self.top=None

    def isempty(self):
        return self.top is None

    def push(self,new_node):
        new_node.next =self.top
        self.top =new_node
        

    def pop(self):
        if self.isempty():
            print("stack is empty")
        else:
            temp=self.top
            self.top=self.top.next
            print("Popped element:",temp.data)

    def display(self):
        if self.isempty():
            print("stack empty")
        else:
            temp = self.top 
            while temp:
                print(temp.data)
                temp=temp.next

s=stack()
s.push(Node(10))
s.push(Node(20))
s.push(Node(30))
s.display()
s.pop()
s.display()
