# Given previous and current, remove current.

class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def delete_node(previous, current):

  previous.next = current.next

head = Node('A')
head.next = Node('B')
head.next.next = Node('C')
head.next.next.next = Node('D')

current = head.next.next
previous = head.next

delete_node(previous, current)

def traverse(head):
  current = head

  while current:
    print(current.data)

    current = current.next

traverse(head)