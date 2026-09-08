# Return the last node of a singly linked list.
# Time: O(n)
# Space: O(1)
class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def last_node(head):
  current = head

  while current:
    if current.next == None:
      return current.data

    current = current.next

  return current.data

head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)

print(last_node(head))