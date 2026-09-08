# Given the head of a singly linked list, print every node's value.
# Time: O(n)
# Space: O(1)
class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def traverse_linked_list(head):
  current = head

  while current:
    print(current.data)

    current = current.next

  print("None")

head = Node(10)
head.next = Node(20)
head.next.next = Node(30)

traverse_linked_list(head)
