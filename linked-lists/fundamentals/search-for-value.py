# Return True if the linked list contains target, otherwise False.
# Time: O(n)
# Space: O(1)
class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def search_value(head, target):
  current = head

  while current:
    if current.data == target:
      return True

    current = current.next

  return False

head = Node(1)
head.next = Node(7)
head.next.next = Node(3)
head.next.next.next = Node(9)

target = 7

print(search_value(head, target))