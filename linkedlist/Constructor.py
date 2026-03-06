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

my_linked_list = LinkedList(4)

print(my_linked_list.head)

    #def append(self, value):
        #create new Node
        #add to the end
    #def prepend(self, value):
        #create new Node
        #add to the start
    #def insert(self, value):
        #
