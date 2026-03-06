# DSA Linked List Notes - Day 1

## Key Concepts

### Node (The Box)
- A Node holds two things: a **value** (data) and a **pointer** (next)
- Think of it as a box with two compartments

```python
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
```

### LinkedList (The Manager)
- Keeps track of the whole chain
- Knows: head (first box), tail (last box), length (how many boxes)

```python
class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1
```

---

## Important Python Concepts

### `__init__` (Constructor)
- Runs automatically when you create a new object
- Sets up the initial state

### `self`
- Means "this particular instance"
- When you create `Node(5)`, self refers to that specific node
- Python passes it automatically, you don't pass it yourself

### Class vs Method
- **Class** = a new type of thing (`class Node`, `class LinkedList`)
- **Method** = an action a thing can do (`def append`, `def pop`)
- Methods live INSIDE a class (indented under it)
- Ask: "Am I creating a new thing, or teaching an existing thing a new trick?"

### When does a method need `value` parameter?
- **Adding something** → needs value (append, prepend, insert)
- **Removing or looking** → no value needed (pop, pop_first, print_list)
- Every method always has `self`

### Why Node and LinkedList are separate classes
- Node only knows about itself (its value and next pointer)
- LinkedList sees the big picture (head, tail, length)
- Like a train: Node = one car, LinkedList = the conductor

### = vs == vs is
- `=` → assign a value (`x = 5`)
- `==` → compare values (`if x == 5`)
- `is` → compare identity (`if x is None`)

---

## Methods Learned

### print_list()
- Uses a `temp` pointer starting at head
- Moves through each node printing its value
- Stops when temp reaches None

```python
def print_list(self):
    temp = self.head
    while temp is not None:
        print(temp.value)
        temp = temp.next
```

### append(value)
- Creates a new node
- If list is empty → new node becomes head AND tail
- If not empty → attach to the end, update tail
- Increase length by 1

```python
def append(self, value):
    new_node = Node(value)
    if self.head is None:
        self.head = new_node
        self.tail = new_node
    else:
        self.tail.next = new_node
        self.tail = new_node
    self.length += 1
```

### pop()
- If empty → return None
- Use two pointers: temp (finds last) and pre (stays one behind)
- Move both until temp reaches the last node
- pre becomes new tail, cut the link
- If list becomes empty → head and tail = None
- Return the removed node (not just the value!)

```python
def pop(self):
    if self.length == 0:
        return None
    temp = self.head
    pre = self.head
    while temp.next:
        pre = temp
        temp = temp.next
    self.tail = pre
    self.tail.next = None
    self.length -= 1
    if self.length == 0:
        self.head = None
        self.tail = None
    return temp
```

### set_value(index, value)
- Uses get() to find the node at that index
- If found → change its value, return True
- If not found → return False

```python
def set_value(self, index, value):
    temp = self.get(index)
    if temp:
        temp.value = value
        return True
    return False
```

---

## Common Mistakes Made Today
1. **Typos**: `self.legth` instead of `self.length`, `self.Length` vs `self.length`
2. **Wrong indentation**: putting `self.length -= 1` inside while loop instead of outside
3. **Returning value vs node**: `return temp.value` vs `return temp` — tests often expect the node
4. **Missing colon**: `if self.length == 0` needs a `:` at the end
5. **Assignment vs comparison**: `if self.head = None` should be `if self.head is None`
6. **Printing objects**: `print(my_linked_list)` shows memory address — use `.value` to get actual data
7. **Terminal vs Python interpreter**: `>>>` is Python, `PS C:\...>` is PowerShell — don't mix them

---

## Still To Learn
- [ ] Insert
- [ ] Remove
- [ ] Reverse
- [ ] 10 LeetCode interview questions from the course