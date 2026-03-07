# DSA Linked List Notes - Day 1

## Core Concepts

### Node (The Box)
- Holds two things: a **value** and a **pointer** to the next node
- Like a box with two compartments

```python
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
```

### LinkedList (The Manager)
- Tracks the whole chain: head (first), tail (last), length (count)
- Like a train conductor managing all the cars

```python
class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1
```

### Why Node and LinkedList are separate classes
- Node only knows about itself (its value and next pointer)
- LinkedList sees the big picture (head, tail, length)
- You wouldn't ask one train car to manage the whole train

---

## Python Fundamentals Learned

### `__init__` (Constructor)
- Runs automatically when you create a new object
- Sets up the initial state of the object

### `self`
- Means "this particular instance"
- Python passes it automatically, you don't pass it yourself
- When `Node(5)` runs, `self` refers to that specific node

### Class vs Method vs Function
- **Class** → a new type of thing (`class Node`, `class LinkedList`)
- **Method** → an action inside a class (`def append`, `def pop`)
- **Function** → an action outside any class (`def find_kth_from_end`)
- Ask: "Am I creating a new thing, or teaching an existing thing a new trick?"

### When does a method need `value`?
- **Adding something** → needs value (append, prepend, insert, set_value)
- **Removing or looking** → no value needed (pop, pop_first, print_list, get)
- Every method always has `self`

### `self.head` vs `head`
- **Inside LinkedList class** → use `self.head` (you own the list)
- **On LeetCode** → use `head` (it's passed to you as a parameter)
- Think: shopkeeper (owns the shelf) vs delivery guy (receives a package)

### Common Python Gotchas
- `=` assign, `==` compare, `is` identity check
- `self.Length` ≠ `self.length` (case sensitive)
- `if x = None` wrong → `if x is None` correct (need `is` not `=`)
- `while temp not None` wrong → `while temp is not None` correct
- Missing `:` after if/while/for/def statements
- `>>>` is Python interpreter, `PS C:\...>` is PowerShell — don't mix them

---

## All LinkedList Methods

### print_list()
- Temp pointer starts at head, walks through printing each value
```python
def print_list(self):
    temp = self.head
    while temp is not None:
        print(temp.value)
        temp = temp.next
```

### append(value) — Add to end
```python
def append(self, value):
    new_node = Node(value)
    if self.length == 0:
        self.head = new_node
        self.tail = new_node
    else:
        self.tail.next = new_node
        self.tail = new_node
    self.length += 1
    return True
```

### pop() — Remove from end
- Two pointers: temp finds last, pre stays one behind
- Return the whole node, not just the value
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

### prepend(value) — Add to start
```python
def prepend(self, value):
    new_node = Node(value)
    if self.length == 0:
        self.head = new_node
        self.tail = new_node
    else:
        new_node.next = self.head
        self.head = new_node
    self.length += 1
    return True
```

### pop_first() — Remove from start
```python
def pop_first(self):
    if self.length == 0:
        return None
    temp = self.head
    self.head = self.head.next
    temp.next = None
    self.length -= 1
    if self.length == 0:
        self.tail = None
    return temp
```

### get(index) — Find node at index
- Uses a loop to move forward `index` times
```python
def get(self, index):
    if index < 0 or index >= self.length:
        return None
    temp = self.head
    for _ in range(index):
        temp = temp.next
    return temp
```

### set_value(index, value) — Change value at index
- Uses get() to find the node, then updates its value
```python
def set_value(self, index, value):
    temp = self.get(index)
    if temp:
        temp.value = value
        return True
    return False
```

### insert(index, value) — Add at specific position
```python
def insert(self, index, value):
    if index < 0 or index > self.length:
        return False
    if index == 0:
        return self.prepend(value)
    if index == self.length:
        return self.append(value)
    new_node = Node(value)
    temp = self.get(index - 1)
    new_node.next = temp.next
    temp.next = new_node
    self.length += 1
    return True
```

### remove(index) — Remove at specific position
```python
def remove(self, index):
    if index < 0 or index >= self.length:
        return None
    if index == 0:
        return self.pop_first()
    if index == self.length - 1:
        return self.pop()
    prev = self.get(index - 1)
    temp = prev.next
    prev.next = temp.next
    temp.next = None
    self.length -= 1
    return temp
```

### reverse() — Reverse the entire list
```python
def reverse(self):
    temp = self.head
    self.head = self.tail
    self.tail = temp
    after = temp.next
    before = None
    for _ in range(self.length):
        after = temp.next
        temp.next = before
        before = temp
        temp = after
```

---

## Techniques Learned

### Tortoise and Hare (Two Pointers — Different Speed)
- Slow moves 1 step, fast moves 2 steps
- Used for: finding middle node, detecting cycles
- `.next` = 1 step, `.next.next` = 2 steps
- To move 1000 steps, use a loop: `for i in range(1000): temp = temp.next`

```python
slow = head
fast = head
while fast is not None and fast.next is not None:
    slow = slow.next
    fast = fast.next.next
```

### Two Pointers — Same Speed, Different Start (Kth from End)
- Move fast k steps ahead first
- Then move both at same speed
- When fast reaches end, slow is at kth from end
- Like two people walking — if one starts k steps ahead, when they reach the wall, the other is k steps behind

```python
def find_kth_from_end(ll, k):
    slow, fast = ll.head, ll.head
    for _ in range(k):
        if fast is None:
            return None
        fast = fast.next
    while fast is not None:
        slow = slow.next
        fast = fast.next
    return slow
```

### Skipping a Node (Removing)
- To remove a node, point over it: `runner.next = runner.next.next`
- You need to be one step BEFORE the node you want to remove

### Remove Duplicates (Two Pointer — Runner Technique)
- Current stays, runner checks all nodes after it
- Compare `runner.next.value == current.value`
```python
def remove_duplicates(self):
    current = self.head
    while current is not None:
        runner = current
        while runner.next is not None:
            if runner.next.value == current.value:
                runner.next = runner.next.next
                self.length -= 1
            else:
                runner = runner.next
        current = current.next
```

---

## LeetCode Problems Solved
- [x] **LeetCode 876** — Middle of the Linked List (tortoise and hare) ✅ 0ms, beats 100%
- [x] **LeetCode 141** — Linked List Cycle (tortoise and hare) ✅
- [ ] **LeetCode 19** — Remove Nth Node From End of List (kth from end + remove)

## Common Mistakes Made Today
1. Typos: `self.legth`, `self.Length`, `fast.k` instead of `fast.next`
2. Wrong indentation: putting code inside loop that should be outside
3. Returning `temp.value` instead of `temp` (tests expect the node)
4. Missing colons after if/while/for statements
5. Using `=` instead of `==` or `is` for comparisons
6. `while` vs `if`: while repeats, if checks once
7. `return` inside a loop exits too early
8. Passing `value` to methods that don't need it (pop, pop_first)
9. Printing objects shows memory address — use `.value` to get actual data

## Still To Do
- [ ] LeetCode 19 — Remove Nth Node From End
- [ ] Remaining LeetCode interview questions from the course
- [ ] Doubly Linked Lists (next topic in course)