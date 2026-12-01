class Node:
    def __init__(self,value):
        self.data=value
        self.next=None

# Stack implementation using Linked List
class stack:
    def __init__(self):
        self.top=None

    # Check if stack is empty
    def isempty(self):
        return self.top is None

    #push function
    def push(self,value):
        new_node=Node(value)
        new_node.next= self.top
        self.top=new_node

    #pop function
    def pop(self):
        if self.isempty():
            print("Stack is empty")
        else:
            temp=self.top
            print("Popped Element:",temp.data)
            self.top=self.top.next

    # Display function
    def display(self):
        if self.isempty():
            print("stack empty")
        else:
            temp=self.top
            while temp:
                print(temp.data)
                temp=temp.next

s = stack()
s.push(10)
s.push(20)
s.push(30)
s.push(40)
s.push(50)
print("Original Stack:")
s.display()
s.pop()
s.display()

