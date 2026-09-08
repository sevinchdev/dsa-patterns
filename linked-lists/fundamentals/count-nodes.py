# Return the number of nodes in a linked list.
# Time: O(n)
# Space: O(1)
class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def count_nodes(head):
  current = head
  count = 0

  while current:
    count += 1

    current = current.next

  return count

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)

print(count_nodes(head))
