class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def reverse_link(previous, current):
  new_node = current.next
  current.next = previous
  previous = current
  current = new_node

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)

previous = head
current = head.next

reverse_link(previous, current)

def traverse(head):
  current = head

  while current:
    print(current.data)

    current = current.next

traverse(head)