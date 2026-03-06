class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self, value):
       #create new Node 
       new_node = Node(value)
       self.head = new_node
       self.tail = new_node
       self.length = 1
       
class printlist:
    def printlist(self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next
