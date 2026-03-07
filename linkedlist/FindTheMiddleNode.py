def find_middle_node(self)
    fast = self.head
    slow = self.head
    while fast is not None and fast.next is not None:
        fast = fast.next.next
        slow = slow.next
    return slow
    